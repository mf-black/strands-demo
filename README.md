This demo is going to show how to get started w/ strands & how to integrate agentcore w/ it 2 get started quickly
01 - get started w your first agent
02 - add tools to your agent
03 - deploy to agentcore

??? - beyond here still up for debate as to what to show / which order

04 - integrate memory
05 - observability
0x - show the Jira system we built in action

## Presenter Notes

### Narrative Thread
The 3-step story is: "it's easy" -> "it's powerful" -> "it's deployable". Make the
transition from 01 to 02 dramatic — run the tricky multi-question prompt (strawberry, maths,
time) in 01 and show it failing, then run the exact same prompt in 02 and nail every answer.
Make the audience feel the problem before you solve it.

### Things to fix before the demo
- "I have 4 requests" says 4 but lists 3 (appears in 02 and 03)
- system_prompt only appears in 03 — either add it to 02 as well or remove it from 03 so
  the only diff between 02 and 03 is the AgentCore wrapping

### Prep
- Have 03 pre-deployed to AWS ahead of time so you can show curl/invoke immediately without
  waiting for a build. Walk through the deploy commands on screen without running them live.
- Bump terminal font to at least 24pt. Code on a projector is unreadable at normal sizes.
- Consider a light terminal theme — dark themes wash out on cheap projectors.

### Timing
- 01: ~3-5 minutes
- 02: ~5-8 minutes (tool concepts need explaining)
- 03: ~5-8 minutes (deploy flow)
- Total: ~15-20 minutes. If you have more time, 04 (memory) and 05 (observability) fill it.

### Anticipated Audience Questions
- "Can it use models other than Bedrock?" — Yes, Strands supports multiple providers
  (Anthropic direct, OpenAI, Ollama, etc.)
- "What tools are available out of the box?" — strands-agents-tools has file read/write,
  shell, HTTP, RAG, and more
- "How much does it cost?" — Strands is open source and free; you pay for Bedrock model
  usage and AgentCore compute
- "How is this different from LangChain?" — Strands is lighter weight, less abstraction,
  more Pythonic. The @tool decorator vs LangChain's tool classes is a good concrete
  comparison