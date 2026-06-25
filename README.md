# 🦙 LLM Local Inference with Ollama

A Python project demonstrating how to run **Large Language Models (LLMs) entirely on your local machine** using **Ollama** — no internet required, no API cost, no data sent to the cloud.

Includes two capabilities:
- **Text generation** with LLaMA 3.1 8B (streaming)
- **Image understanding** with LLaMA 3.2 Vision 11B

---

## 📌 Project Overview

| Item | Detail |
|---|---|
| **Task** | Local LLM Inference — Text & Vision |
| **Models** | LLaMA 3.1 8B, LLaMA 3.2 Vision 11B |
| **Framework** | Ollama |
| **Internet required** | ❌ No |
| **API cost** | ❌ Free |
| **Data privacy** | ✅ 100% local |

---

## 🌍 Real-World Applications

| Domain | Human Need | How Local LLM Helps |
|---|---|---|
| 🏢 **Enterprise** | Use AI on confidential internal documents without data leaking to the cloud | Run LLM locally — data never leaves the company's servers |
| 🏥 **Healthcare** | Process sensitive patient records and medical notes with AI | HIPAA-compliant AI inference with zero cloud exposure |
| 🏦 **Finance & Banking** | Analyze financial reports and client data with AI | Local inference ensures regulatory compliance and data security |
| ✈️ **Offline Environments** | Use AI in locations with no internet — ships, aircraft, remote sites | Ollama runs entirely offline once models are downloaded |
| 💰 **Cost Reduction** | Avoid paying per-token API costs at scale | Free unlimited inference after initial model download |
| 👁️ **Vision Applications** | Describe, analyze, and extract information from images locally | LLaMA 3.2 Vision processes images without uploading them anywhere |
| 🌐 **Multilingual** | Generate and respond in Vietnamese and other languages without API limits | Local models support multiple languages with no rate limits |

> **The core insight:** OpenAI charges per token and receives your data. Ollama lets you run equally powerful models on your own hardware — free, private, and available offline. This is increasingly important for companies handling sensitive data, and for developers building AI applications at scale without per-request costs.

---

## 🗂️ Project Structure

```
llm-local-ollama/
├── ollama_text.py         # Streaming text generation with LLaMA 3.1 8B
├── ollama_image.py        # Image understanding with LLaMA 3.2 Vision 11B
├── notebook.ipynb         # End-to-end walkthrough
├── project_summary.md     # Technical summary
├── requirements.txt       # Required packages
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

### 1. Install Ollama

```bash
# macOS / Linux
curl -fsSL https://ollama.com/install.sh | sh

# Windows
# Download from https://ollama.com/download
```

### 2. Pull Models

```bash
ollama pull llama3.1:8b
ollama pull llama3.2-vision:11b
```

### 3. Install Python Dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 Usage

### Text Generation (Streaming)

```bash
python ollama_text.py
```

### Image Understanding

```bash
python ollama_image.py
```

---

## 📄 Scripts

### `ollama_text.py`
Runs **LLaMA 3.1 8B** locally with **streaming** output — prints each word as it is generated, just like ChatGPT:

```python
response = chat(
    model='llama3.1:8b',
    messages=[{'role': 'user', 'content': 'Hãy giới thiệu về các thành phố lớn ở Việt Nam trong 100 câu'}],
    stream=True
)
for chunk in response:
    print(chunk.message.content, end="", flush=True)
```

### `ollama_image.py`
Runs **LLaMA 3.2 Vision 11B** locally to **describe the content of an image**:

```python
response = chat(
    model='llama3.2-vision:11b',
    messages=[{
        'role': 'user',
        'content': 'what is in this image?',
        'images': ['test_image.jpg']
    }]
)
print(response.message.content)
```

---

## 🧠 How It Works

```
ollama_text.py:

User Prompt
    ↓
Ollama (local server)
    ↓
LLaMA 3.1 8B (running on your machine)
    ↓
Streaming tokens → printed word by word
```

```
ollama_image.py:

Image file + Text question
    ↓
Ollama (local server)
    ↓
LLaMA 3.2 Vision 11B (running on your machine)
    ↓
Text description of image content
```

---

## ☁️ OpenAI API vs Ollama Local

| | OpenAI API | Ollama Local |
|---|---|---|
| **Cost** | Pay per token | Free |
| **Privacy** | Data sent to cloud | 100% local |
| **Internet** | Required | Not required |
| **Speed** | Fast (cloud GPU) | Depends on hardware |
| **Setup** | API key only | Install Ollama + pull model |

---

## 🛠️ Requirements

```
ollama
```

---

## 📚 References

- [Ollama](https://ollama.com/)
- [LLaMA 3.1 — Meta AI](https://llama.meta.com/)
- [LLaMA 3.2 Vision — Meta AI](https://llama.meta.com/)
- [Ollama Python SDK](https://github.com/ollama/ollama-python)
