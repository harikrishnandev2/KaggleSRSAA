# tools/text_cleaner.py
import re
from typing import Dict

class TextCleanerTool:
    def run(self, input: Dict) -> Dict:
        raw = input.get('text', '')
        cleaned = self.clean(raw)
        return {'cleaned_text': cleaned}

    def clean(self, s: str) -> str:
        s = re.sub(r"\s+", " ", s).strip()
        return s
