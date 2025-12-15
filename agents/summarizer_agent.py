from anthropic import Anthropic

class SummarizerAgent:
    def __init__(self, client: Anthropic):
        self.client = client

    def summarize(self, text: str) -> str:
        """
        Summarizes the provided text into concise bullet points.
        """
        print(f"  [Summarizer Agent] Summarizing findings...")
        
        prompt = f"""
        You are a generic summarizer.
        Please summarize the following text into concise bullet points.
        Capture the most important facts.
        
        TEXT TO SUMMARIZE:
        {text}
        """
        
        message = self.client.messages.create(
            model="claude-3-haiku-20240307",
            max_tokens=500,
            temperature=0,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        summary = message.content[0].text
        print(f"  [Summarizer Agent] Summary complete.")
        return summary
