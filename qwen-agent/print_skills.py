from qwen_agent.tools import TOOL_REGISTRY

# Get the list of supported skills (tool names)
skills = list(TOOL_REGISTRY.keys())
print(skills)