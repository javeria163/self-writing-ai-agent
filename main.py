import sys
import os
from dotenv import load_dotenv
load_dotenv()

from agent.loop import run_agent
from agent.github_pr import create_pr

def main():
    if len(sys.argv) < 2:
        task = input("Enter your task: ")
    else:
        task = " ".join(sys.argv[1:])
    
    print(f"\n🤖 AI Agent Starting...")
    result = run_agent(task)
    
    if result["success"]:
        print(f"\n✅ Done in {result['attempts']} attempt(s)!")
        print("\n📤 Opening GitHub PR...")
        pr_url = create_pr(task, result["code"], result["tests"])
        print(f"🎉 PR opened at: {pr_url}")
    else:
        print(f"\n❌ Agent failed after {result['attempts']} attempts")

if __name__ == "__main__":
    main()