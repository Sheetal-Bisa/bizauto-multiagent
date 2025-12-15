from anthropic import Anthropic
from tools.web_search import WebSearchTool

class ResearchAgent:
    def __init__(self, client: Anthropic):
        self.client = client
        self.search_tool = WebSearchTool()

    def research(self, topic: str) -> str:
        """
        Conducts research on the given topic using the WebSearchTool
        and then uses Claude to refine the raw findings.
        """
        print(f"  [Research Agent] Starting research on: {topic}")
        
        # 1. Get raw data from the search tool
        raw_results = self.search_tool.search(topic)
        
        # 2. Use Claude to process and organize these findings
        prompt = f"""
        You are a Market Research Assistant. 
        I have gathered the following search results about "{topic}":
        
        {raw_results}
        
        Please analyze these valid search results and extract the key information.
        Focus on market trends, key players, and consumer sentiment.
        Return a structured research summary.
        """
        
        message = self.client.messages.create(
            model="claude-3-haiku-20240307",
            max_tokens=1000,
            temperature=0,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        findings = message.content[0].text
        print(f"  [Research Agent] Research complete.")
        return findings
