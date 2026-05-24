# 02 - Agent Architectures

Different architectures define how agents process tasks, manage complexity, and maintain reliability. Choosing the right architecture is critical for balancing performance, cost, and accuracy.

## Popular Architectures

### Single-Agent (ReAct)
A simple, linear loop of thought, action, and observation. The model decides on the next step based on the immediate history. While flexible, it can sometimes "lose the thread" of long-term goals in complex tasks.

### Plan-and-Execute
This architecture decouples the high-level planning from the granular execution.
- **Planner**: An LLM (often a more powerful one like GPT-4o) creates a comprehensive sequence of steps required to achieve the goal.
- **Executor**: A specialized agent (or a simpler model) carries out each step in the plan one by one.
- **Re-planner**: After execution, a re-planner evaluates the results and updates the plan if necessary. This approach is much more robust for complex, multi-stage workflows.

### Reflexion & Self-Correction
Agents in this architecture reflect on their past actions, errors, and feedback to improve future performance. Before finalizing an answer, the agent "critiques" its own work, identifying logical fallacies or missing information, and iterates until the quality meets a predefined threshold.

### State Machine / Graph-based Agents
Modern frameworks like LangGraph treat agentic workflows as directed graphs.
- **Nodes**: Represent specific functions or LLM calls (e.g., "retrieve", "format", "check_quality").
- **Edges**: Define the transition logic between nodes, often based on conditional checks.
This provides **deterministic control** over the agent's behavior, allowing developers to enforce specific paths (e.g., "always run a safety check before calling the database").

## Choosing an Architecture
The choice depends on several factors:
- **Task Complexity**: Single-agent ReAct is fine for basic lookups; Plan-and-Execute is better for multi-step research.
- **Reliability Requirements**: Graph-based agents are essential for production systems where behavior must be predictable.
- **Latency Constraints**: Highly iterative architectures (like Reflexion) increase latency but improve accuracy.
- **Context Management**: Plan-and-Execute helps keep the context window clean by only focusing on the current sub-task during execution.
