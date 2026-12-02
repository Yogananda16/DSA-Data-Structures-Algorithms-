
MAX_TOOL_CALLS = 8
MAX_TOKENS = 20000

tool_calls = 0
tokens_used = 0

while not task_completed:
    if tool_calls >= MAX_TOOL_CALLS:
        raise RuntimeError("Tool limit reached")

    if tokens_used >= MAX_TOKENS:
        raise RuntimeError("Token budget reached")

    result = run_next_step()

    tool_calls += result.tool_calls
    tokens_used += result.tokens_used
    task_completed = result.completed
