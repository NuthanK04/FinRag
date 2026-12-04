import re

ALIASES = {
    'TCS': r'\b(?:tcs|tata consultancy services)\b',
    'Infosys': r'\binfosys\b',
    'Wipro': r'\bwipro\b',
    'HCLTech': r'\b(?:hcltech|hcl technologies|hcl tech)\b',
    'Tech Mahindra': r'\b(?:tech mahindra|techm)\b',
}


def optimize_query(question, company=None, financial_year=None):
    text = question
    # Metadata is removed only when the corresponding filter is active.
    if company in ALIASES:
        text = re.sub(ALIASES[company], ' ', text, flags=re.I)
    if financial_year:
        start, end = financial_year.split('-')
        text = re.sub(r'\b(?:fy\s*)?' + start + r'\s*[-–/]\s*(?:20)?' + end + r'\b', ' ', text, flags=re.I)
        text = re.sub(r'\bfy\s*(?:20)?' + end + r'\b', ' ', text, flags=re.I)
    text = re.sub(r'\b(?:explain|summarize|compare|please|what|was|were|is|are|the|of|for|in|and|to|about)\b', ' ', text, flags=re.I)
    text = ' '.join(re.findall(r'\w+', text.lower()))
    if not text:
        return question
    expansions = []
    if re.search(r'\bstrateg(?:y|ies|ic)\b', text):
        expansions += ['strategy', 'strategic priorities', 'growth', 'transformation']
    if re.search(r'\b(?:ai|genai|artificial intelligence)\b', text):
        expansions += ['artificial intelligence', 'generative AI', 'AI capabilities']
    if 'outlook' in text:
        expansions += ['future opportunities', 'business outlook', 'market demand']
    return ' '.join(dict.fromkeys((' '.join([text, *expansions])).lower().split()))
