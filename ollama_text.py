from ollama import chat

response = chat(
    model='llama3.1:8b',
    messages=[{'role': 'user', 'content': 'Hãy giới thiệu về các thành phố lớn ở Việt Nam trong 100 câu'}],
    stream=True
)
for chunk in response:
    print(chunk.message.content, end="", flush=True)