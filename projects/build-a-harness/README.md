# Build a harness

[Original project](https://deep-agnt.com/projects/build-a-harness) · 12 of 12 steps passed on Deep-Agnt

Build a coding-agent loop around a supplied workspace with five tools: list files, read files, write files, search and run tests.

[harness.py](harness.py) describes the tools, dispatches calls, checks writes against the lesson’s test-directory rules, and returns results with their originating call IDs. Tool schemas copy their outer input containers. Failed tests are reported as test results, while execution failures and refused writes are marked as tool errors.

The loop keeps the actual assistant content and tool results in history. It processes each allowed reply before deciding whether the turn budget is exhausted, returning either an answer or an explanatory stopping message.

This specializes the general agent’s tool loop to a coding workspace. The prompt advises reading before writing, while the write guard enforces specific path checks. Those checks are not a filesystem sandbox.
