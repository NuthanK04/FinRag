from time import perf_counter
from app.agents.state import AgentState
from app.services.financial_service import financial_service


class FinancialAgent:
    METRIC_ALIASES = {'assets': 'total_assets', 'equity': 'total_equity', 'liabilities': 'total_liabilities', 'cash_flow': 'operating_cash_flow'}
    RATIO_ALIASES = {'profit_margin': 'net_profit_margin', 'roe': 'return_on_equity', 'roa': 'return_on_assets', **{x: x for x in ('current_ratio', 'debt_to_equity', 'operating_margin', 'gross_profit_margin', 'free_cash_flow')}}
    GROWTH_METRICS = {'revenue_growth', 'net_profit_growth', 'total_assets_growth', 'total_equity_growth', 'operating_cash_flow_growth'}
    DEFAULT_METRICS = ['revenue', 'net_profit', 'total_assets', 'total_equity', 'eps', 'operating_cash_flow']

    def __init__(self):
        self.service = financial_service

    def resolve_years(self, companies, requested_years, statement_type):
        if requested_years:
            for year in requested_years:
                self.service.previous_year(year)
            return list(dict.fromkeys(requested_years))
        available = [{r.financial_year for r in self.service.get_metrics(company=c, statement_type=statement_type)} for c in companies]
        common = set.intersection(*available) if available else set()
        return [max(common)] if common else []

    def run(self, state: AgentState):
        start = perf_counter()
        companies = state.get('companies', [])
        requested_years = state.get('financial_years', [])
        statement_type = state.get('statement_type') or 'consolidated'
        question = state['question'].lower()
        results, sources, warnings, errors = [], [], [], []

        def finish(status):
            unique = {(s['company'], s['financial_year'], s['metric'], s['source'], s['page']): s for s in sources}
            return {'financial_results': results, 'sources': [{**s, 'source_id': f'F{i}'} for i, s in enumerate(unique.values(), 1)], 'warnings': warnings, 'errors': errors, 'completed_agents': ['financial'], 'execution_trace': [{'agent': 'financial', 'status': status, 'result_count': len(results), 'duration_ms': round((perf_counter()-start)*1000, 2)}]}

        if not companies:
            warnings.append('A company must be specified for verified financial analysis.')
            return finish('unavailable')
        try:
            years = self.resolve_years(companies, requested_years, statement_type)
        except ValueError as error:
            errors.append(str(error))
            return finish('failed')
        if not years:
            warnings.append('No common verified financial period is available.')
            return finish('unavailable')
        if not requested_years:
            warnings.append(f'No financial year specified. Using latest common available period: {years[0]}.')

        raw, ratios, growth = [], [], []
        for metric in state.get('metrics', []):
            if metric in self.RATIO_ALIASES:
                ratios.append(self.RATIO_ALIASES[metric])
            elif metric in self.GROWTH_METRICS:
                growth.append(metric)
            else:
                raw.append(self.METRIC_ALIASES.get(metric, metric))
        phrases = {'net profit margin': 'net_profit_margin', 'return on equity': 'return_on_equity', 'return on assets': 'return_on_assets', 'current ratio': 'current_ratio', 'debt to equity': 'debt_to_equity', 'debt-to-equity': 'debt_to_equity', 'operating margin': 'operating_margin', 'gross profit margin': 'gross_profit_margin', 'free cash flow': 'free_cash_flow'}
        for phrase, name in phrases.items():
            if phrase in question:
                ratios.append(name)
        if 'growth' in question:
            growth.extend(f'{m}_growth' for m in raw if f'{m}_growth' in self.GROWTH_METRICS)
            if not growth:
                growth.extend(sorted(self.GROWTH_METRICS))
        if not (raw or ratios or growth):
            raw = self.DEFAULT_METRICS.copy()
            ratios = ['net_profit_margin', 'return_on_equity', 'return_on_assets', 'current_ratio']
        raw, ratios, growth = [list(dict.fromkeys(items)) for items in (raw, ratios, growth)]

        for company in companies:
            for year in years:
                records = self.service.get_metrics(company=company, financial_year=year, statement_type=statement_type)
                if not records:
                    warnings.append(f'No verified data for {company}, {year}, {statement_type}.')
                    continue
                result = {'company': company, 'financial_year': year, 'statement_type': statement_type, 'metrics': [], 'ratios': [], 'growth': []}
                for metric in raw:
                    try:
                        record = self.service.select_metric(records, metric, unit='per_share' if metric in ('eps', 'diluted_eps') else 'crore')
                        result['metrics'].append(record.model_dump(mode='json'))
                        sources.append(self.service.create_source(record).model_dump(mode='json'))
                    except ValueError as error:
                        warnings.append(f'{company} {year}: {error}')
                for category, names, method in [('ratios', ratios, self.service.get_ratios), ('growth', growth, self.service.get_growth)]:
                    if not names:
                        continue
                    for item in method(company=company, financial_year=year, statement_type=statement_type):
                        if item.name not in names:
                            continue
                        result[category].append(item.model_dump(mode='json'))
                        sources.extend(s.model_dump(mode='json') for s in item.sources)
                        if item.status == 'unavailable':
                            warnings.append(f'{company} {year}: {item.name} unavailable. {item.reason}')
                results.append(result)
        has_data = any(r['metrics'] or any(i['status'] == 'available' for i in r['ratios'] + r['growth']) for r in results)
        return finish(('partial' if warnings else 'completed') if has_data else 'unavailable')


financial_agent = FinancialAgent()
