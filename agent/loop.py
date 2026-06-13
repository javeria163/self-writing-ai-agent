import os
from groq import Groq
from agent.prompts import SYSTEM_PROMPT, FIX_PROMPT
from agent.sandbox import run_code_in_sandbox

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def parse_response(response: str):
    code = ""
    tests = ""
    
    if "# CODE" in response and "# TESTS" in response:
        parts = response.split("# TESTS")
        code_part = parts[0].replace("# CODE", "").strip()
        tests_part = parts[1].strip()
        code = code_part
        tests = tests_part
    
    return code, tests

def run_agent(task: str, max_retries: int = 5):
    print(f"\n🤖 Task: {task}")
    print("=" * 50)
    
    # First attempt
    print("✍️  Writing code...")
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": task}
        ]
    )
    
    reply = response.choices[0].message.content
    code, tests = parse_response(reply)
    
    for attempt in range(max_retries):
        print(f"🧪 Running tests (attempt {attempt + 1}/{max_retries})...")
        result = run_code_in_sandbox(code, tests)
        
        if result["passed"]:
            print("✅ Tests passed!")
            return {"success": True, "code": code, "tests": tests, "attempts": attempt + 1}
        
        print(f"❌ Tests failed, fixing...")
        print(result["output"][:500])
        
        # Ask AI to fix
        fix_response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": task},
                {"role": "assistant", "content": reply},
                {"role": "user", "content": FIX_PROMPT.format(error=result["output"][:1000])}
            ]
        )
        
        reply = fix_response.choices[0].message.content
        code, tests = parse_response(reply)
    
    print("💀 Agent gave up after max retries")
    return {"success": False, "code": code, "tests": tests, "attempts": max_retries}