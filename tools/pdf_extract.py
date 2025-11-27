# tools/pdf_extract.py
from typing import Dict
import io

class PDFExtractTool:
    def run(self, input: Dict) -> Dict:
        # input: {'file_bytes': b'...', 'url': 'http...'}
        text = ''
        if 'file_bytes' in input:
            text = self.extract_from_bytes(input['file_bytes'])
        elif 'url' in input:
            text = self.extract_from_url(input['url'])
        return {'text': text}

    def extract_from_bytes(self, b: bytes) -> str:
        # use PyPDF2 or pdfminer.six in real implementation
        return ''
