def price_call(input_tokens, output_tokens, price):
    
    in_tokens = input_tokens * price['input']
    out_tokens = output_tokens * price['output']

    return -((-(in_tokens + out_tokens)) // 1_000_000)


EMPTY_LEDGER = {"calls": 0, "input_tokens": 0, "output_tokens": 0, "micro": 0}


def add_call(ledger, reply, price):
    input_tokens, output_tokens = usage_of(reply)

    return {
        "calls": ledger['calls'] + 1,
        "input_tokens": ledger['input_tokens'] + input_tokens,
        'output_tokens': ledger['output_tokens'] + output_tokens,
        'micro': ledger['micro'] + price_call(input_tokens, output_tokens, price)
    }


def receipt(ledger):

    calls = ledger["calls"]
    in_tokens = ledger["input_tokens"]
    out_tokens = ledger["output_tokens"]
    cost = ledger["micro"] / 1_000_000
    
    return f"calls: {calls} | in: {in_tokens} | out: {out_tokens} | cost: ${cost:.4f}"
