# Deep-Agnt practice guide

This collection contains Python implementations written while working through [Deep-Agnt](https://deep-agnt.com), beginning in December 2026. It is an ongoing practice series, with individual exercises and three guided builds. The exercises cover model calls, structured output, retries, tokenization, streaming and sampling. The three builds combine these ideas into a model client, a general agent and a coding harness.

## Start with the three builds

| Build | Main responsibility | README |
| --- | --- | --- |
| Model client | Obtain and account for usable model replies, including history, retries, continuation and JSON correction. | [Client guide](projects/build-a-model-client/README.md) |
| General agent | Execute requested tools, retain their results and develop usage and trace-evaluation helpers. | [Agent guide](projects/an-agent-from-scratch-step-by-step/README.md) |
| Coding harness | Apply a tool loop to a workspace with file tools, test output and a write refusal rule. | [Harness guide](projects/build-a-harness/README.md) |

These are related designs, not a shared library wired into one application. Their functions sometimes have different contracts despite similar names. The model client handles response usability. The general agent adds action and observation. The coding harness gives those actions a specific working environment.

## Connections worth following

- **State:** the Chat problem rolls back an appended user message on failure. The model-client build constructs a new completed history. The agent loop must retain tool calls as well as text.
- **Stopping:** a transport failure, invalid JSON, truncated text, requested tool and exhausted turn budget require different next steps. One generic retry cannot represent all of them.
- **Counting:** total attempts and retries after an initial call differ by one. Dollar-per-million and micro-dollar-per-million prices differ by a factor of a million. Per-call rounding and rounding after aggregation answer different accounting contracts.
- **Observations:** the text-stream helpers, JSON-fragment parser and full event assembler recover different kinds of information. A text fragment is not a completed reply or an executable tool call.
- **Rules:** a prompt explains intended behaviour. A guard enforces a particular restriction in code. The coding harness checks specified test-directory path patterns before writing.

## Individual problems

- [001 · Extracting an object from a reply](problems/001-get-the-json-out-of-a-models-reply/README.md)
- [002 · Checking the shape and fields](problems/002-validate-llm-structured-output/README.md)
- [003 · Retrying a temporary failure](problems/003-retry-a-failed-model-call/README.md)
- [012 · Seeing what the tokenizer adds](problems/012-round-trip-text-through-a-tokenizer/README.md)
- [014 · Formatting a prompt versus a training example](problems/014-format-a-conversation-with-a-chat-template/README.md)
- [036 · Knowing when streamed JSON is complete](problems/036-parse-json-from-a-stream/README.md)
- [038 · Backoff and failure handling across a batch](problems/038-batch-calls-without-tripping-the-rate-limit/README.md)
- [060 · Reading more than the reply text](problems/060-make-your-first-model-call/README.md)
- [061 · Keeping a conversation consistent across failures](problems/061-carry-the-conversation-yourself/README.md)
- [062 · Correcting a reply through validation feedback](problems/062-ask-again-when-the-json-is-wrong/README.md)
- [063 · Preserving why a reply stopped](problems/063-handle-the-reply-that-got-cut-off/README.md)
- [064 · Cost units and where rounding happens](problems/064-price-a-call/README.md)
- [065 · Reconstructing text and tool calls from events](problems/065-assemble-a-reply-from-a-stream/README.md)
- [066 · Separating model scores from token selection](problems/066-sample-the-next-token/README.md)
