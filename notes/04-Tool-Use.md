# 04 - Tool Use and Function Calling

Agents become powerful by interacting with the real world through tools. This capability transforms an LLM from a "chat box" into an "action engine."

## Key Concepts

### Function Calling
The ability of an LLM to output structured data (like JSON) that maps directly to a specific function signature. Instead of parsing text, developers receive clean, typed arguments.

### Tool Discovery
For systems with hundreds of tools, providing all of them in the prompt is impossible (and confusing).
- **Dynamic Selection**: Use a "router" or a retrieval step to find the top $K$ relevant tools based on the user's intent before passing them to the agent.

## Advanced Techniques for Reliability

### Handling Tool Errors & Retries
Tools often fail due to network issues, invalid inputs, or API rate limits.
- **Graceful Failure**: The agent should receive the error message as an "Observation." A well-trained agent can then reason about the error (e.g., "The search failed because the date format was wrong") and retry with corrected parameters.
- **Circuit Breakers**: Prevent the agent from getting stuck in an infinite loop of failing tool calls by setting a maximum retry limit.

### Few-shot Prompting for Tools
Complex tools with many parameters can be difficult for models to use correctly.
- **Examples**: Provide 2-3 examples in the system prompt showing a "Thought" and the corresponding "Action" (tool call). This significantly improves the model's accuracy in selecting the right tool and formatting the JSON correctly.

### Sandboxing & Security
Executing tool code (like Python scripts) must happen in secure, isolated environments (e.g., Docker containers or E2B sandboxes). This prevents the agent from accidentally (or maliciously) damaging the host system.

## Best Practices
- **Descriptive Names & Docstrings**: The LLM relies entirely on these to understand when and how to use a tool. Be explicit about what each parameter does.
- **Structured Outputs**: Always prefer JSON-mode or native function calling over raw string parsing.
- **Output Truncation**: If a tool returns a massive amount of data (e.g., a full 100-page PDF), truncate or summarize the output before sending it back to the agent to save context space.
- **Minimalism**: Only provide the tools necessary for the current task to reduce "distraction" and improve selection speed.
