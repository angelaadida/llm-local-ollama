# Project Summary — LLM Local Inference with Ollama

## Objective
Run Large Language Models entirely on a local machine using Ollama — demonstrating both text generation with streaming and image understanding, with zero cloud dependency.

## Technical Stack

| Component | Detail |
|---|---|
| **Framework** | Ollama |
| **Text Model** | LLaMA 3.1 8B |
| **Vision Model** | LLaMA 3.2 Vision 11B |
| **Streaming** | Yes — token-by-token output |
| **Internet required** | No |
| **Cost** | Free |

## Implementation Details

### ollama_text.py
- Calls `llama3.1:8b` running locally via Ollama
- `stream=True` enables token-by-token output — prints each word as generated
- `flush=True` ensures immediate display without buffering
- Prompt in Vietnamese — demonstrates multilingual capability

### ollama_image.py
- Calls `llama3.2-vision:11b` — a multimodal model that processes both text and images
- Passes image file path directly in the message payload
- Model describes image content in natural language
- Entire process runs locally — image never uploaded anywhere

## Key Difference vs OpenAI API

| | OpenAI API | Ollama Local |
|---|---|---|
| **Cost** | Pay per token | Free |
| **Privacy** | Data sent to cloud | 100% local |
| **Internet** | Required | Not required |
| **Setup** | API key only | Install Ollama + pull model |

## Project Structure

```
llm-local-ollama/
├── ollama_text.py
├── ollama_image.py
├── notebook.ipynb
├── project_summary.md
├── requirements.txt
├── .gitignore
└── README.md
```

## References
- [Ollama](https://ollama.com/)
- [LLaMA 3.1 — Meta AI](https://llama.meta.com/)
- [LLaMA 3.2 Vision — Meta AI](https://llama.meta.com/)
- [Ollama Python SDK](https://github.com/ollama/ollama-python)
