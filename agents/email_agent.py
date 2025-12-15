from anthropic import Anthropic

class EmailAgent:
    def __init__(self, client: Anthropic):
        self.client = client

    def draft_email(self, report: str) -> str:
        """
        Drafts a professional email to stakeholders summarizing the report.
        """
        print(f"  [Email Agent] Drafting email...")
        
        prompt = f"""
        You are a Professional Communications Specialist.
        Based on the full report below, write a professional email to the "Strategy Team".
        
        The email should be brief, high-level, and attached (metaphorically) to the report.
        Highlight the single most important actionable insight.
        
        FULL REPORT:
        {report}
        """
        
        message = self.client.messages.create(
            model="claude-3-haiku-20240307",
            max_tokens=800,
            temperature=0,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        email = message.content[0].text
        print(f"  [Email Agent] Email drafted.")
        return email
