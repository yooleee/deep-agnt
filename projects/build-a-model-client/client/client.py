import time


def new_client(model, price, system=None, sleep=time.sleep):
    
    return {
        "model": model, "price": price, "system": system,
        "sleep": sleep, "history": [], "ledger": EMPTY_LEDGER.copy()
    }


def call(client, messages):

    response = call_with_retry(
        lambda: ask(client['model'], messages, system=client['system']),
        sleep=client['sleep'])

    
    client['ledger'] = add_call(client['ledger'], response, client['price'])
    return response


def send(client, text):

    messages = client['history'] + [user_message(text)]

    response, _ = ask_whole(lambda msgs: call(client, messages), messages)
    client['history'] = add_turn(client['history'], text, response)

    return response


def send_json(client, prompt, schema):
    json_object = ask_json(
        lambda msgs: call(client, client['history']),
         prompt, schema)

    return json_object
