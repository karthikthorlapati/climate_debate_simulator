# 🌍 Multi-Agent Climate Policy Debate Simulator

An AI-powered simulation that orchestrates a structured debate between three geopolitical entities (**USA, EU, and China**) on global climate policy. This project demonstrates the power of **Multi-Agent Systems**, **Retrieval-Augmented Generation (RAG)**, and **Local-First AI**.



## 🚀 Key Features
* **Multi-Agent Orchestration:** Manages a turn-based debate with distinct personas (USA, EU, China).
* **Local RAG (Retrieval-Augmented Generation):** Agents "read" local JSON policy documents to ground their arguments in factual national interests.
* **Local-First AI:** Powered by **Ollama (Llama 3 8B)**, running entirely on your hardware for privacy and zero cost.
* **Containerized Architecture:** Orchestrated via Docker Compose for a seamless "one-command" setup.
* **Transcript Export:** Interactive UI allows users to download the full debate as a `.txt` file.

## 🛠️ Tech Stack
* **Backend:** FastAPI (Python 3.12)
* **AI Engine:** Ollama (Llama 3 8B)
* **Orchestration:** Docker & Docker Compose
* **Communication:** HTTPX (Async Python)
* **Frontend:** HTML5, Vanilla JavaScript, Water.css

## 📋 Prerequisites
* [Docker Desktop](https://www.docker.com/products/docker-desktop/)
* [Ollama](https://ollama.com/)
* **Disk Space:** ~5GB on the `D:` drive for model weights.

## ⚙️ Setup & Installation

### 1. Configure Local Model Storage (D: Drive)
To prevent your `C:` drive from filling up, this project is configured to use the `D:` drive for AI models.
1.  Create the folder: `D:\OllamaModels`
2.  Add a Windows Environment Variable:
    * **Name:** `OLLAMA_MODELS`
    * **Value:** `D:\OllamaModels`
3.  Restart Ollama and pull the model:
    ```powershell
    ollama pull llama3:8b
    ```

### 2. Launch with Docker
Navigate to your project folder and run:
```powershell
docker-compose up --build