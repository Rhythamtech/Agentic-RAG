# 06 - Evaluation and Observability

Reliability is the biggest hurdle for production agentic systems. Because agents are non-deterministic and can take many different paths to solve a problem, traditional software testing is often insufficient.

## Evaluation Strategies

### Deterministic Evaluations
These are objective, binary tests that check for specific outcomes:
- **JSON Validation**: Does the agent output correctly formatted JSON for tool calls?
- **Exact Match (EM)**: Did the agent retrieve the specific ID or fact requested?
- **Python Execution**: If the agent writes code, does it execute without errors?

### LLM-as-a-Judge (G-Eval)
Using a more powerful model (e.g., GPT-4o) to grade the performance of a smaller or more specialized agent. The "judge" model is given a rubric and asked to score the agent's output on dimensions like:
- **Faithfulness**: Is the answer derived solely from the retrieved documents?
- **Helpfulness**: Does the answer actually address the user's intent?
- **Relevance**: Are the tool calls made by the agent necessary and appropriate?

### Human-in-the-loop (HITL)
For high-stakes actions (like executing a trade or deleting a file), the agent should pause and request human approval. This provides a safety net and allows for real-time feedback.

## Popular Benchmarks
- **GAIA (General AI Assistants)**: Tasks that are conceptually simple for humans but challenging for AI, requiring tool use and multi-step reasoning.
- **AgentBench**: A comprehensive framework to evaluate LLMs as agents across various domains like OS, Database, and Knowledge Graph.
- **SWE-bench**: Specifically for software engineering tasks, evaluating an agent's ability to resolve real GitHub issues.

## Observability & Tracing

### Tracing the "Thought" Process
Standard logging isn't enough. You need to capture the full trace of:
- **System Prompts**: The instructions given to the agent.
- **Tool Calls & Outputs**: Exactly what data was passed and what was returned.
- **Intermediate Reasoning**: The "Thought" blocks that explain *why* the agent took an action.
Tools like **LangSmith**, **Phoenix**, or **Arize** are essential for visualizing these traces.

### Cost & Latency Tracking
Agent loops can be expensive. Monitoring the number of tokens used per task and the total time taken (latency) helps identify bottlenecks and optimize model selection.

### Guardrails
Implementing runtime constraints to prevent unwanted behaviors:
- **PII Redaction**: Automatically masking sensitive data in tool outputs.
- **Content Filtering**: Ensuring the agent's output remains within safety guidelines.
- **Regex Checks**: Forcing the model to follow specific output formats.
