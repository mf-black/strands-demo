* Install AgentCore Runtime Python SDK (deploys agent functions as HTTP services.):
    pip install bedrock-agentcore
* Import the runtime:
    from bedrock_agentcore.runtime import BedrockAgentCoreApp
* initialize the app:
    app = BedrockAgentCoreApp()
* Decorate your function & change slightly:
    @app.entrypoint
    def invoke(payload):
        """Process user input and return a response"""
        user_message = payload.get("prompt", "Hello")
        result = agent(user_message)
        return {"result": result.message}

    if __name__ == "__main__":
        app.run()  # <- starts a web server on port 8080
* Test locally:
    python my_agent.py

    curl -X POST http://localhost:8080/invocations \
    -H "Content-Type: application/json" \
    -d '{"prompt": "I have 4 requests: 1. What is the time right now? 2. Calculate 3111696 / 74088 3. Tell me how many letter Rs are in the word strawberry 🍓"}'

http POST :8080/invocations \
    prompt="I have 4 requests: 1. What is the time right now? 2. Calculate 3111696 / 74088 3. Tell me how many letter Rs are in the word strawberry 🍓"

* Deploy using Starter Toolkit (For quick prototyping):
    pip install bedrock-agentcore-starter-toolkit
* Update requirements.txt:
    bedrock-agentcore
# Configure your agent
agentcore configure --entrypoint 03-agent/agent.py

# Optional: Local testing (requires Docker, Finch, or Podman)
agentcore launch --local
agentcore invoke -l '{"prompt": "Hello"}'

# Deploy to AWS
agentcore launch

# Test your agent with CLI
agentcore invoke '{"prompt": "Hello"}'

## Line by Line

Everything from 02 is the same — the imports, the letter_counter tool, the tools list.
The only new things are:

`from bedrock_agentcore.runtime import BedrockAgentCoreApp`
Import the AgentCore Runtime SDK. This is the bridge between your agent code and AWS
infrastructure. It wraps your agent in an HTTP service that AgentCore knows how to deploy,
scale, and manage.

`system_prompt=("Always provide a complete summary...")`
A new keyword argument on the Agent constructor. The system prompt is an instruction the
model always follows — it's not part of the user's message, it's a persistent directive that
shapes the agent's behaviour. Here it ensures the response is well-structured, which matters
more now because the output is going over HTTP to a caller rather than being streamed to a
terminal.

`app = BedrockAgentCoreApp()`
Create an instance of the AgentCore application. This is the runtime container that will
host your agent as a web service.

`@app.entrypoint`
A decorator (like @tool from 02) that registers the function below as the handler for
incoming requests. When a request hits your deployed agent, this is the function that runs.

`def invoke(payload):`
The handler function. `payload` is a dictionary parsed from the incoming JSON request body.
You define the contract — here we expect a "prompt" key, defaulting to "Hello" if missing.

`user_message = payload.get("prompt", "Hello")`
Pull the prompt out of the request payload. Standard Python dictionary access with a
default.

`response = agent(user_message)`
Same agent() call as 01 and 02. The agent doesn't know or care that it's running inside a
web service now.

`return str(response)`
Return the result. AgentCore serialises this into the HTTP response body. The comment notes
it needs to be JSON serialisable, hence str().

`if __name__ == "__main__": app.run()`
The standard Python entry point. app.run() starts a local web server on port 8080. This is
the same code that runs locally for testing and gets deployed to AWS — no separate "deploy
version" needed.

**The pitch**: We added 4 things to go from a local script to a deployable service: one
import, one app instance, one decorator on a handler function, and app.run(). The agent code
itself didn't change at all. Same agent, same tools — now accessible as an HTTP endpoint you
can deploy to AWS with a single CLI command.
