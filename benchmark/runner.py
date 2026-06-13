import json
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv
load_dotenv()

from agent.loop import run_agent
from agent.github_pr import create_pr

def run_benchmark():
    with open("benchmark/tasks.json") as f:
        tasks = json.load(f)
    
    results = []
    passed = 0
    failed = 0
    
    print("🚀 Starting benchmark run...")
    print("=" * 50)
    
    for task in tasks:
        print(f"\n📝 Task {task['id']}/20: {task['task'][:50]}...")
        
        result = run_agent(task["task"])
        
        if result["success"]:
            passed += 1
            status = "✅ PASSED"
            # Open a PR for passed tasks
            create_pr(task["task"], result["code"], result["tests"])
        else:
            failed += 1
            status = "❌ FAILED"
        
        results.append({
            "id": task["id"],
            "task": task["task"],
            "status": status,
            "attempts": result["attempts"]
        })
        
        print(f"{status} in {result['attempts']} attempt(s)")
    
    # Print final summary
    print("\n" + "=" * 50)
    print("📊 BENCHMARK RESULTS")
    print("=" * 50)
    print(f"✅ Passed: {passed}/20")
    print(f"❌ Failed: {failed}/20")
    print(f"📈 Pass Rate: {(passed/20)*100:.1f}%")
    print("=" * 50)
    
    # Save results to file
    with open("benchmark/results.json", "w") as f:
        json.dump({
            "passed": passed,
            "failed": failed,
            "pass_rate": f"{(passed/20)*100:.1f}%",
            "results": results
        }, f, indent=2)
    
    print("💾 Results saved to benchmark/results.json")
    return passed, failed

if __name__ == "__main__":
    run_benchmark()