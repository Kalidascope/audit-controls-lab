from anthropic import Anthropic

client = Anthropic()

message = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=200,
    messages=[
        {"role": "user", "content": "In one sentence, what is a pull request?"}
    ],
)

print(message.content[0].text)