SYSTEM_PROMPT = """You are an expert Python developer.
When given a task, write a solution and tests.

You MUST respond in EXACTLY this format with no extra text before or after:

# CODE
def your_function():
    pass

# TESTS
def test_your_function():
    assert your_function() == expected

Do not include any markdown backticks. Do not include any explanations. Just the code."""

FIX_PROMPT = """The code failed with this error:
{error}

Fix it. Respond in EXACTLY this format with no extra text:

# CODE
def your_function():
    pass

# TESTS
def test_your_function():
    assert your_function() == expected

Do not include any markdown backticks."""