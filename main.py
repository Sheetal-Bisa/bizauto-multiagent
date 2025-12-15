import os
import sys
from dotenv import load_dotenv
from agents.manager_agent import ManagerAgent

def main():
    # 1. Load environment variables
    load_dotenv()
    
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        print("Error: ANTHROPIC_API_KEY not found in .env file.")
        print("Please copy .env.example to .env and add your API key.")
        return

    # 2. Define the business task
    task_description = "Analyze the current market for AI-powered coffee makers"
    
    # 3. Instantiate and run the Manager Agent
    manager = ManagerAgent(api_key=api_key)
    results = manager.run(task_description)
    
    # 4. Output the results
    print("\\n\\n================ FINAL REPORT ================")
    print(results['report'])
    print("\\n\\n================ DRAFT EMAIL =================")
    print(results['email'])
    
    # Optional: Save to files
    with open("final_report.md", "w") as f:
        f.write(results['report'])
    
    with open("draft_email.txt", "w") as f:
        f.write(results['email'])
        
    print(f"\\n[System] Outputs saved to 'final_report.md' and 'draft_email.txt'")

if __name__ == "__main__":
    main()
