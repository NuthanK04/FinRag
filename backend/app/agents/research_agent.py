from time import perf_counter

from app.agents.state import AgentState
from app.services.rag_service import rag_service


class ResearchAgent:
    async def run(self, state: AgentState):
        start = perf_counter()
        results, sources, warnings, errors = [], [], [], []
        try:
            analysis = dict(state['query_analysis'])
            # Run sequentially; local Qdrant must not be opened by another process.
            documents, missing = await rag_service.retrieve_documents(
                state['question'], analysis
            )
            for item in missing:
                warnings.append(f'Unavailable report: {item}')
            for doc in documents:
                if not doc.get('text') or not doc.get('source') or not doc.get('page'):
                    continue
                source = {
                    'source_id': f'R{len(sources) + 1}',
                    'company': doc.get('company'),
                    'financial_year': doc.get('financial_year'),
                    'source': doc['source'],
                    'page': doc['page'],
                    'chunk_id': doc.get('chunk_id'),
                    'score': doc.get('score'),
                    'retrieval_methods': doc.get('retrieval_methods', []),
                }
                sources.append(source)
                results.append({**source, 'text': doc['text']})
            if not results:
                warnings.append('No usable research evidence retrieved.')
        except Exception as exc:
            errors.append(f'Research retrieval failed: {type(exc).__name__}: {exc}')
        status = ('failed' if errors else 'unavailable' if not results
                  else 'partial' if warnings else 'completed')
        return {
            'research_results': results,
            'sources': sources,
            'warnings': warnings,
            'errors': errors,
            'completed_agents': ['research'],
            'execution_trace': [{
                'agent': 'research', 'status': status,
                'result_count': len(results),
                'duration_ms': round((perf_counter() - start) * 1000, 2),
            }],
        }


research_agent = ResearchAgent()
