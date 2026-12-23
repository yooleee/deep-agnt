# An agent from scratch, step by step

[Original project](https://deep-agnt.com/projects/agent-step-by-step) · 28 of 28 steps passed on Deep-Agnt

Build a tool-using agent, plus helpers for retries, usage budgets and evaluating recorded runs.

[agent/loop.py](agent/loop.py) sends a task to the model, executes requested tools through a registry, and adds the assistant content and tool results to the conversation. It repeats until the model returns text or the turn limit is exhausted. [Reply parsing](agent/parse.py) and [tool handling](agent/tools.py) preserve the content blocks and call IDs needed to connect requests with results.

[Retry](agent/retry.py) and [budget](agent/budget.py) helpers are separate from the main loop. [evals/grade.py](evals/grade.py) groups trace events by turn number, sorts the records, locates the first error turn and compares normalized answers. Interleaved lines update the same turn record.

Unlike the model client, this project executes actions. The coding harness specializes that pattern to file operations and tests. The platform supplies earlier functions and supporting objects during the exercises.
