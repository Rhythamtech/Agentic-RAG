from utils.tools import list_all_files, grep, read_file
from pydantic_ai import Agent
from pydantic_ai.messages import (
    ModelRequest, 
    ModelResponse, 
    TextPart, 
    ToolCallPart, 
    ToolReturnPart, 
    UserPromptPart, 
    SystemPromptPart
)
from dotenv import load_dotenv
import json
import ast

load_dotenv()

agent = Agent(
    model="groq:openai/gpt-oss-20b",
    tools=[list_all_files, grep, read_file],
    instructions=("Search notes with list_files, grep, read_file. Cite files. at end "
                  "If evidence is missing, say so."),
)

response = agent.run_sync("How do agent collab each other in 60 words?")

# Final Output
print("\n" + "="*50)
print("FINAL RESPONSE")
print("="*50)
print(response.output)

print("\n" + "="*50)
print("USAGE SUMMARY")
print("="*50)
print(f"Total Requests: {response.usage.requests}")
print(f"Tool Calls: {response.usage.tool_calls}")
print(f"Input Tokens: {response.usage.input_tokens}")
print(f"Output Tokens: {response.usage.output_tokens}")

print("\n" + "="*50)
print("VERBOSE MESSAGE HISTORY")
print("="*50)

for i, message in enumerate(response.new_messages()):
    print(f"\n[Message {i}: {type(message).__name__}]")
    
    if isinstance(message, ModelRequest):
        for part in message.parts:
            if isinstance(part, SystemPromptPart):
                print(f"  System: {part.content}")
            elif isinstance(part, UserPromptPart):
                print(f"  User: {part.content}")
            elif isinstance(part, ToolReturnPart):
                # Format tool return content if it's JSON-like
                content = part.content
                if isinstance(content, str) and (content.startswith('[') or content.startswith('{')):
                    try:
                        # Try to format it as a list if it's a string representation of a list
                        val = ast.literal_eval(content)
                        content = json.dumps(val, indent=2)
                    except:
                        pass
                print(f"  Tool Return [{part.tool_name}]:\n    {content}")
                
    elif isinstance(message, ModelResponse):
        for part in message.parts:
            if isinstance(part, TextPart):
                if part.content:
                    print(f"  Assistant Thought: {part.content}")
            elif isinstance(part, ToolCallPart):
                args = part.args
                if not isinstance(args, str):
                    args = json.dumps(args)
                print(f"  Tool Call [{part.tool_name}]: {args}")
