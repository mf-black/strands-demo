* Show how easy it is to get started
* Show it running with the default:
    Amazon Bedrock; Claude Sonnet from the region of your credentials
    e.g. region = us-east-1 -> default model id: us.anthropic.claude-sonnet-4-20250514-v1:0
* Uncomment the model override to show a dumber/cheaper model (Haiku)
* Run it a few times — without tools, it may get answers wrong (e.g. letter counting)

## Line by Line

`from strands import Agent`
Import the Agent class from the Strands SDK. This is the core building block — one class
that handles the entire agent loop: sending your prompt to the model, parsing the response,
executing any tool calls, and looping back until the model is done.

`agent = Agent()`
Create an agent with zero configuration. Behind the scenes this defaults to Amazon Bedrock
as the model provider and picks Claude Sonnet as the model. It uses your existing AWS
credentials (environment variables, AWS profile, IAM role — whatever's configured). No API
keys, no config files, no model selection needed.

`message = input("User:")`
Grab a prompt from the user at the terminal. (Standard Python, nothing Strands-specific.)

`agent(message)`
Call the agent with the user's message. The agent is callable — you invoke it like a
function. It sends the message to Bedrock, streams the response back to stdout, and returns
the result. This single call handles the full conversation turn including any tool use loops.

**The pitch**: Import, create, call. Three meaningful lines to go from nothing to a working
AI agent backed by Bedrock. Everything else — model selection, credential handling,
streaming — is handled by sensible defaults.
