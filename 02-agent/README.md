* Add import for `tool`: `from strands import Agent, tool`
* Add strands_tools imports: `from strands_tools import calculator, current_time`
* Show custom tool creation using `@tool` decorator (`letter_counter`)
* Emphasize we are using Haiku — a dumber/cheaper model
* Tools compensate for the model's limitations
* Run it multiple times to show consistency of answers

## Line by Line

`from strands import Agent, tool`
Same Agent import as before, but now we also import `tool` — this is a decorator that lets
you turn any Python function into a tool the agent can use. Strands reads the function's
name, type hints, and docstring to automatically generate the tool schema that gets sent to
the model.

`from strands_tools import calculator, current_time`
Import two pre-built tools from the `strands-agents-tools` package — a community/official
library of ready-made tools. Instead of building everything yourself, you can pull tools off
the shelf. `calculator` does maths, `current_time` gets the clock.

`@tool`
The decorator. Stick this on any Python function and it becomes a tool the agent can call.
The model sees the function name, the argument names/types, and the docstring — that's how
it knows when and how to use it.

`def letter_counter(word: str, letter: str) -> int:`
A regular Python function. The type hints (str, int) matter here — Strands uses them to
build the tool's input schema so the model knows what types to pass. The function name
`letter_counter` becomes the tool name the model sees.

**The docstring**
This is critical — it's not just documentation for humans. The model reads this description
to decide when to use the tool and what to pass. A bad docstring means the model won't use
the tool correctly.

**The function body**
Just plain Python. Validation, then `word.lower().count(letter.lower())`. Nothing
Strands-specific. Your tool can do anything Python can do.

`agent = Agent(model="...", tools=[calculator, current_time, letter_counter])`
Create the agent instance again, but this time with two keyword arguments:
- `model` — explicitly set to Haiku (cheaper/faster/dumber) to prove that tools compensate
  for model limitations
- `tools` — a list of tools the agent can use. Mix and match pre-built and custom tools in
  the same list.

`message = """..."""`
A hardcoded prompt with 3 questions. Each question maps to a tool: current_time, calculator,
letter_counter.

`agent(message)`
Same callable pattern as 01. But now the agent loop does more — the model sees the available
tools, decides which ones to call, Strands executes them, feeds results back to the model,
and the model produces a final answer using those results.

**The pitch**: The only new concepts from 01 are the `@tool` decorator and the `tools=[]`
keyword argument. You write a normal Python function, decorate it, and pass it in. The model
figures out when to use it. And we're running on Haiku — a cheaper, less capable model — yet
it now gets every answer right because the tools handle the hard parts.