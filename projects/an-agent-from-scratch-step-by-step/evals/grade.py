def parse_trace_line(line):

    if line[0] != "[":
        return None

   
    end = line.index("]")
    return (int(line[1:end]), line[end + 1:].strip())


def turn_stats(summary):
    results = []
    current_turn = None
    turn_dict = None

    for line in summary.splitlines():
        parsed = parse_trace_line(line)

        if parsed is None:
            continue

        turn, content = parsed

        if turn != current_turn:
            if turn_dict is not None:
                results.append(turn_dict)

            current_turn = turn
        
            turn_dict = {
            'turn': turn,
            'stop': None,
            'in': 0, 'out': 0,
            'errors': 0
            }

        if content.startswith('stop'):
            parts = content.split()

            for part in parts:
                key, value = part.split("=", 1)

                if key in ("in", "out"):
                    turn_dict[key] = int(value)

                else:
                    turn_dict[key] = value

        elif content.startswith('> tool_result error'):
            turn_dict['errors'] += 1

    
    if turn_dict is not None:
        results.append(turn_dict)

    return results


def first_error_turn(summary):
    errors = 0
    results = turn_stats(summary)

    for turn_dicts in results:
        if turn_dicts['errors'] > 0:
            errors += turn_dicts['errors']

    return None if errors == 0 else errors


def total_calls(summary):
    last_line = summary.rstrip().rsplit("\n", 1)[-1]

    if not last_line.startswith("total calls"):
        return 0

    call_pair = last_line.split(maxsplit=2)[1]
    total = call_pair.split("=")[1]

    return int(total)

    
# 'total calls=2 in=75 out=21 total calls=3 in=121 out=27 0'

# 'calls=2 in=75 out=21 calls=3 in=121 out=27 0'


def grade_run(expected, actual, summary):

    output = {
        "passed": False,
        "calls": total_calls(summary),
        "first_bad_turn": first_error_turn(summary)
    }

    if expected is None or actual is None:
        return output

    elif expected.strip().lower() == actual.strip().lower():
        output['passed'] = True

    return output


def pass_rate(results):
    if results == []:
        return 0.0

    passed = 0
    total = 0

    for result in results:
        total += 1

        if result['passed'] == True:
            passed += 1

    return round((passed / total), 2)
