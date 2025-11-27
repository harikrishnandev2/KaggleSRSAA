# tools/citation.py
class CitationManagerTool:
    def run(self, input: dict) -> dict:
        # input: {'items': [{'text':..., 'url':..., 'source':...}, ...]}
        # produce numbered citations and a mapping
        citations = []
        for idx, it in enumerate(input.get('items', []), start=1):
            citations.append({'id': idx, 'title': it.get('title'), 'url': it.get('url')})
        return {'citations': citations}
