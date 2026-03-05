from strands import Agent
agent = Agent(
        model="anthropic.claude-3-haiku-20240307-v1:0"
        )
message = """
I have 4 requests:

1. What is the time right now?
2. Calculate 3111696 / 74088
3. Tell me how many letter R's are in the word "strawberry" 🍓
"""
agent(message)
