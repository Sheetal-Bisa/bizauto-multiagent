from anthropic import Anthropic

class CompetitorAnalysisAgent:
    def __init__(self, client: Anthropic):
        self.client = client

    def analyze(self, research_findings: str) -> str:
        """
        Identifies potential competitors from the research findings
        and creates a comparison analysis.
        """
        print(f"  [Competitor Agent] Analyzing competitors...")
        
        prompt = f"""
        You are a Competitor Analysis Expert.
        Based on the following market research findings, identify the likely competitors
        (if mentioned, or infer generic types of competitors if specific names aren't clear).
        
        RESEARCH FINDINGS:
        {research_findings}
        
        Output a Comparison Table (in Markdown format) comparing:
        - Competitor Name/Type
        - Key Features
        - Pricing Strategy (inferred)
        - Strengths
        - Weaknesses
        """
        
        message = self.client.messages.create(
            model="claude-3-haiku-20240307",
            max_tokens=1000,
            temperature=0,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        analysis = message.content[0].text
        print(f"  [Competitor Agent] Analysis complete.")
        return analysis
