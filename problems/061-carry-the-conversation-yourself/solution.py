class Chat:
    """A conversation with a model."""

    def __init__(self, llm, system):
        self.llm = llm
        self.system = system
        self.messages = []


    def send(self, text):
        """Send the user's message. Return the model's reply."""

        user_message = {"role": "user", "content": text}
        self.messages.append(user_message)

        try: 
            response = self.llm.messages.create(
                system=self.system,
                messages=list(self.messages),
                max_tokens=300,
            )

        except Exception:
            self.messages.pop()
            raise

        self.messages.append({"role": "assistant", "content": response.text})
        return response.text
