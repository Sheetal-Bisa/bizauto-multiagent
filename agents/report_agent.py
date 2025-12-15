from anthropic import Anthropic

class ReportAgent:
    def __init__(self, client: Anthropic):
        self.client = client

    def generate_report(self, task: str, research_data: str, summary: str, competitor_analysis: str) -> str:
        """
        Synthesizes all collected data into a comprehensive business report.
        """
        print(f"  [Report Agent] Generating final report...")
        
        prompt = f"""
        You are a Business Intelligence Reporter.
        Create a professional report for the task: "{task}".
        
        Combine the following inputs into a cohesive markdown report.
        
        1. RESEARCH DATA:
        {research_data}
        
        2. SUMMARY:
        {summary}
        
        3. COMPETITOR ANALYSIS:
        {competitor_analysis}
        
        Required Sections:
        1. Title & Introduction
        2. Executive Summary
        3. Market Overview (from research)
        4. Competitor Landscape
        5. Key Insights & Recommendations
        """
        
        message = self.client.messages.create(
            model="claude-3-haiku-20240307",
            max_tokens=2000,
            temperature=0,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        report = message.content[0].text
        print(f"  [Report Agent] Report generated.")
        return report
