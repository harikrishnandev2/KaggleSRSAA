# agents/research_agent.py
from tools.web_search import WebSearchTool
from tools.pdf_extract import PDFExtractTool
from tools.text_cleaner import TextCleanerTool
from tools.summarizer import SummarizerTool
from tools.citation import CitationManagerTool
from tools.action_writer import ActionWriterTool

class ResearchAgent:
    def __init__(self, model_client):
        self.search = WebSearchTool()
        self.extract = PDFExtractTool()
        self.clean = TextCleanerTool()
        self.summarizer = SummarizerTool(model_client)
        self.citation = CitationManagerTool()
        self.writer = ActionWriterTool()

    def run_topic(self, topic: str, user_files=None, actions=None):
        plan = self.plan(topic)
        snippets = self.search.run({'query': topic})['snippets']
        extracted_texts = []
        for s in snippets:
            if 'url' in s and s.get('is_pdf'):
                txt = self.extract.run({'url': s['url']})['text']
                extracted_texts.append({'text': txt, 'meta': s})
            else:
                extracted_texts.append({'text': s['snippet'], 'meta': s})
        cleaned = [self.clean.run({'text': e['text']})['cleaned_text'] for e in extracted_texts]
        structured = self.summarizer.run({'texts': cleaned, 'topic': topic})['structured_summary']
        citations = self.citation.run({'items': snippets})['citations']
        # Attach citations into structured summary
        structured['Citations'] = citations
        actions_out = self.writer.run({'structured_summary': structured, 'actions': actions or ['email','report','checklist']})['outputs']
        return {'structured_summary': structured, 'actions': actions_out}

    def plan(self, topic):
        # simple planner: decide search queries and depth
        return {'queries': [topic, f"{topic} trends 2024 2025", f"{topic} key stats"]}
