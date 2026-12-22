KINDS = ("input", "output", "cache_read", "cache_write")

def raw_cost(usage, price):
    """The raw cost of one call"""

    cost = 0

    for kind in KINDS:
        cost += usage.get(kind + "_tokens", 0) * price[kind]

    return cost


def call_cost(usage, price):
    """The cost of one call, in micro-dollars, rounded up."""

    return -(-raw_cost(usage, price) // 1_000_000)

    

def cost_report(calls, prices):
    """Totals by model and overall, and the models that could not be priced."""
    

    by_model = {}
    unknown = set()

        
    for call in calls:
        
        model = call["model"]
        usage = call["usage"]

        if model not in prices:
            unknown.add(model)
            continue

        cost = raw_cost(usage, prices[model])
        by_model[model] = by_model.get(model, 0) + cost
        
    totals = -(-sum(by_model.values()) // 1_000_000)

    for model, cost in by_model.items():
        by_model[model] = -(-cost // 1_000_000)
    

    return {
        "total": totals,
        "by_model": by_model,
        "unknown": sorted(unknown)
        }

