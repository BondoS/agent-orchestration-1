# Mini-Agent Orchestration

A minimal Python multi-agent system that demonstrates how LLM-based agents plan, delegate, and use tools — without any framework.

## What it does

You describe a program you want built. A **Manager** agent breaks the goal into steps, then delegates each step to a specialized **Worker** agent that loops with the LLM until the job is done.

**Demo flow:**
1. User asks: *"Build a Fibonacci calculator"*
2. Manager hands the task to a **Coder** worker → LLM writes the code → worker saves it to disk
3. Manager hands the file to a **Tester** worker → LLM reads the file → verifies it → signals done

## Architecture

```
main.py          Entry point — takes user input, bootstraps the system
manager.py       Planner — sequences tasks, assigns worker personas
worker.py        Control loop — calls LLM repeatedly until task completes
tools.py         File I/O — gives the agent hands to read/write local files
skills/
  coder.md       System prompt for the coding persona
  tester.md      System prompt for the QA persona
```

### How the control loop works

The key mechanic is in `worker.py`. Each iteration:

1. Send the current message history to the LLM
2. Check the response for a **tool signal** (`WRITE_FILE:` or `READ_FILE:`)
3. Execute the corresponding Python function
4. Inject the result back into message history as a `user` message
5. Repeat — until the model outputs `TASK_COMPLETE` or max iterations is hit

This is the raw engine behind all agentic tool use: the model outputs a signal, code handles it, the result feeds back in.

## Installation

```bash
cd projects/mini-agent-orchestration
uv sync
```

Set your API key:

```bash
# If using OpenRouter
export OPENROUTER_API_KEY=your_openrouter_key

# OR if using OpenAI directly
export OPENAI_API_KEY=your_openai_key
```

> Don't have `uv`? Install it with `curl -LsSf https://astral.sh/uv/install.sh | sh`
>
> Don't have an API key? [OpenRouter](https://openrouter.ai) provides free credits and access to many models.

## Run

```bash
uv run python main.py
```

Then type your request at the prompt:

```
What program should the team build? Create a script that calculates Fibonacci numbers.
```

The system will print each step as it runs and write `output.py` to disk when done.

## API Support

- **OpenRouter** (default) — free credits, access to many models. Set `OPENROUTER_API_KEY`.
- **OpenAI** — if you prefer direct access. Set `OPENAI_API_KEY`.

## Limitations (by design)

- Tool calls use **string parsing**, not function-calling APIs — intentional simplicity
- The task plan is **hardcoded** (write → test), not LLM-generated
- No error recovery between steps
