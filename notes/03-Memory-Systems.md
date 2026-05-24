# 03 - Memory Systems in Agents

Memory allows agents to maintain context across long conversations, learn from past interactions, and handle complex multi-step tasks by storing and retrieving relevant information.

## Core Types of Memory

### Short-Term Memory
This is effectively the **context window** of the LLM. It stores the current conversation history and intermediate reasoning steps. However, as the conversation grows, this space becomes limited and expensive.

### Long-Term Memory
External storage used to retrieve relevant information from past experiences or large datasets. This is typically implemented using:
- **Vector Databases**: For semantic search and RAG.
- **Relational Databases**: For structured state (e.g., user preferences).

## Advanced Implementation Techniques

### Summary & Sliding Windows
To prevent the context window from overflowing, agents can summarize old parts of the conversation or use a "sliding window" that only keeps the most recent $N$ messages.

### Knowledge Graphs (Graph RAG)
Traditional RAG relies on vector similarity, which can miss complex relationships. **Graph RAG** uses a Knowledge Graph (nodes and edges) to store information.
- **Why it matters**: It allows the agent to reason about connections (e.g., "Find the CEO of the company that acquired X").
- **Implementation**: Entities and their relationships are extracted from text and stored in a graph database like Neo4j or FalkorDB.

### Entity-based Memory
Instead of just storing raw text chunks, the agent explicitly extracts and maintains a "profile" for specific entities (people, projects, concepts).
- **Process**: When new information about an entity is found, the agent updates the existing record rather than adding a new one. This ensures a "single source of truth" for critical facts.

### Episodic vs. Semantic Memory
- **Episodic**: Recording specific sequences of events or actions taken by the agent (e.g., "On Tuesday, I successfully called the 'search' tool with query 'Y'").
- **Semantic**: Storing generalized knowledge or "facts" learned over time (e.g., "The client prefers PDF reports over Excel").

## Challenges in Memory Management
- **Relevance**: Ensuring the most important information is retrieved without "distracting" the model with noise.
- **Privacy**: Carefully managing what sensitive information is stored in long-term memory.
- **State Consistency**: Ensuring that memory remains accurate as facts change over time.
