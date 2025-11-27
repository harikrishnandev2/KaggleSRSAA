# tools/web_search.py
from typing import List, Dict

class WebSearchTool:
    """Light wrapper: for Kaggle demo use a simulated search or simple SERP API.
    In production replace search_simulate with real search API.
    """
    def __init__(self, max_results=5):
        self.max_results = max_results

    def run(self, input: Dict) -> Dict:
        query = input.get('query')
        # For offline demo: use pre-saved search snippets or Kaggle dataset
        snippets = self.search_simulate(query)
        return {'snippets': snippets}

    def search_simulate(self, query: str) -> List[Dict]:
        # Return list of dicts: {'title':..., 'url':..., 'snippet':..., 'source_type': 'news|paper|blog'}
        # In demo notebook we load these from example JSON if internet disallowed.
        return []
