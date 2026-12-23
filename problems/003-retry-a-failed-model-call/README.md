# Retry a Failed Model Call

Level 1 · easy · LLM Fundamentals

[Original problem](https://deep-agnt.com/problems/3) · [Solution](solution.py)

Retry a supplied function after temporary rate-limit, timeout or server failures, within a fixed number of total attempts. Other exceptions propagate immediately.

`call_with_retry` uses exponential delays between attempts and re-raises the final failure when the budget is exhausted. Three attempts allow two waits, with no wait after the last failure. The lesson supplies the error classes and sleep function.
