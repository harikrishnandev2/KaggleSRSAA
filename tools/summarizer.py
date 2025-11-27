# tools/summarizer.py
from typing import Dict, List

class SummarizerTool:
    def __init__(self, model_client):
        self.client = model_client

    def run(self, input: Dict) -> Dict:
        texts = input.get('texts', [])
        topic = input.get('topic')
        # Call model with structured prompt to get JSON output
        prompt = self.make_prompt(topic, texts)
        response = self.client.complete(prompt)
        # Expect a JSON string in response; parse it
        return {'structured_summary': response}

    def make_prompt(self, topic, texts):
        # Build prompt to instruct model to produce JSON with fields:
        # Overview, Key Insights (list), Important Data Points (list of {value, source}), Risks, Opportunities, Summary
        return ''
