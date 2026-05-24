# 05 - Multi-Agent Collaboration

Complex problems are often better solved by a team of specialized agents rather than a single generalist. This modular approach improves reliability, makes debugging easier, and allows for parallel execution.

## Collaboration Patterns

### Hierarchical (Supervisor)
A "Manager" or "Supervisor" agent receives the high-level goal and delegates specific sub-tasks to specialized "Worker" agents (e.g., a "Researcher" and a "Writer"). The supervisor reviews the workers' outputs before finalizing the answer.

### Sequential (Chains)
Agents work in a "pipeline," where the output of one is the input for the next. For example: `Researcher -> Analyst -> Reviewer -> Formatter`. This is excellent for linear workflows with clear stages.

### Joint-Roleplay (Debate)
Agents take on different personas (e.g., "Developer" and "Security Auditor") to review a proposal. By debating the pros and cons, the team often arrives at a more robust solution than any single agent could produce.

## Advanced Coordination Strategies

### Agent Routing & Handoffs
In dynamic systems, an agent may realize it doesn't have the right tools for a task and "handoff" the conversation to another agent.
- **Example**: A "General Assistant" agent detects a complex coding question and routes the entire state to a "Software Engineer" agent.
- **Mechanism**: This is often implemented using a router function that evaluates the last message and selects the next "active" agent in the graph.

### Shared State Management
When multiple agents work together, they need a way to share information.
- **Global State (Blackboard)**: A shared object or database where all agents can read and write findings. This prevents redundant work (e.g., two agents searching for the same fact).
- **Thread History**: Passing the entire conversation history between agents. However, this can quickly exhaust the context window.
- **Scoped State**: Only passing the *relevant* pieces of information needed for the next agent's specific task.

## Challenges & Solutions
- **Communication Overhead**: Too much "chatter" between agents can increase cost and latency. Use clear protocols and structured outputs to keep communication efficient.
- **Infinite Loops**: Agents might disagree indefinitely. Implement a "Max Iterations" limit or a "Human-in-the-loop" break to resolve deadlocks.
- **State Consistency**: Ensuring that if one agent updates a fact, all other agents are aware of it. Using a centralized "State" object (as in LangGraph) is the standard solution.
