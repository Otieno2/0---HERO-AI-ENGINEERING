# Chapter 60 — Project 7: Tool-using AI agent framework

A bounded tool loop. The only built-in tools are a safe arithmetic evaluator and a read-only search over the included sample notes. There is no shell, filesystem write, network or remote-action tool. The model proposes actions in a production agent; the application must validate and authorise every call.

```bash
PYTHONPATH=. python -m tool_agent.cli "Find the incident procedure and calculate 18 times 4." --demo
python -m pytest -q
```
