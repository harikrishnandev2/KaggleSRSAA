# tools/action_writer.py
class ActionWriterTool:
    def run(self, input: dict) -> dict:
        summary = input['structured_summary']
        actions = input.get('actions', ['email', 'report', 'checklist'])
        outputs = {}
        if 'email' in actions:
            outputs['email'] = self.make_email(summary)
        if 'report' in actions:
            outputs['report_md'] = self.make_report(summary)
        if 'checklist' in actions:
            outputs['checklist'] = self.make_checklist(summary)
        return {'outputs': outputs}

    def make_email(self, summary):
        # Return a concise email draft
        return 'Subject: Research Summary\n\n' + summary.get('Summary', '')

    def make_report(self, summary):
        # Build markdown sections
        md = f"# {summary.get('Overview','Research Summary')}\n\n"
        # append sections
        return md

    def make_checklist(self, summary):
        # Convert Key Insights / Opportunities into TODOs
        return []
