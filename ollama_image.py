from ollama import chat

image_path = "test_image.jpg"

response = chat(
    model='llama3.2-vision:11b',
    messages=[{
        'role': 'user',
        'content': 'what is in this image?',
        "images": [image_path]
    }],
)

print(response.message.content)