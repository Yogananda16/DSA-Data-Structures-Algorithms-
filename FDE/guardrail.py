MAX_TOOL_CALLS = 5
for attempt in range(MAX_TOOL_CALLS):
    result = run_next_agent_step()

    if result.is_complete:
        break
else:
        raise RuntimeError("Agent exceeded tool-call limit")