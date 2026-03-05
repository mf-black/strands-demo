# Ensure that you have Python 3.10+ installed.
#   ❯ python3.13 -m venv .venv && source .venv/bin/activate
# Activate the virtual environment:
#   ❯ source .venv/bin/activate
# install the strands-agents SDK package:
#   ❯ pip install strands-agents

from strands import Agent

# Create an agent 
agent = Agent(
    model="anthropic.claude-3-haiku-20240307-v1:0"
)

# message = input("User:")

# Ask the agent a question
message = """
I have 4 requests:

1. What is the time right now?
2. Calculate 3111696 / 74088
3. Tell me how many letter R's are in the word "strawberry" 🍓
"""
agent(message)
