# Multi-Agent Business Automation System

A Python-based multi-agent system powered by Anthropic's Claude to automate business workflows.

## Agents
1. **Manager Agent**: Orchestrates the entire workflow.
2. **Research Agent**: Gathers market information (Mock or Real Web Search).
3. **Summarizer Agent**: Condenses findings into bullet points.
4. **Competitor Agent**: Analyzes competitors and creates comparison tables.
5. **Report Agent**: Generates a full markdown business report.
6. **Email Agent**: Drafts a professional executive summary email.

## Setup

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure API Key**
   - Copy `.env.example` to `.env`
   - Add your Anthropic API Key:
     ```
     ANTHROPIC_API_KEY=sk-ant-...
     ```

3. **Run the System**
   ```bash
   python main.py
   ```

## Customization
- **Agents**: Logic for each agent is in `agents/`.
- **Search Tool**: The mock search tool is in `tools/web_search.py`. You can replace the mock return string with a real API call (e.g., using `requests` to call Serper or Google Search).
- **Task**: Change the `task_description` variable in `main.py` to analyze different topics.
