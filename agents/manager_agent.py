from anthropic import Anthropic
from agents.research_agent import ResearchAgent
from agents.summarizer_agent import SummarizerAgent
from agents.competitor_agent import CompetitorAnalysisAgent
from agents.report_agent import ReportAgent
from agents.email_agent import EmailAgent

class ManagerAgent:
    def __init__(self, api_key: str):
        self.client = Anthropic(api_key=api_key)
        
        # Initialize all sub-agents
        self.research_agent = ResearchAgent(self.client)
        self.summarizer_agent = SummarizerAgent(self.client)
        self.competitor_agent = CompetitorAnalysisAgent(self.client)
        self.report_agent = ReportAgent(self.client)
        self.email_agent = EmailAgent(self.client)

    def run(self, task: str):
        """
        Orchestrates the workflow:
        1. Research
        2. Summarize
        3. Competitor Analysis
        4. Generate Report
        5. Draft Email
        """
        print(f"\\n=== Manager Agent Started: {task} ===\\n")
        
        # Step 1: Research
        research_findings = self.research_agent.research(task)
        
        # Step 2: Summarize
        summary = self.summarizer_agent.summarize(research_findings)
        
        # Step 3: Competitor Analysis
        competitor_analysis = self.competitor_agent.analyze(research_findings)
        
        # Step 4: Report Generation
        report = self.report_agent.generate_report(task, research_findings, summary, competitor_analysis)
        
        # Step 5: Email Drafting
        email_draft = self.email_agent.draft_email(report)
        
        print(f"\\n=== Manager Agent Finished ===\\n")
        
        # Return the final artifacts
        return {
            "report": report,
            "email": email_draft,
            "research": research_findings
        }
