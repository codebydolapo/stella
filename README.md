# Stella AI 🌌
A persistent, agentic AI assistant built with **LangGraph** and **Gemini 2.5**.

## 🚀 Features
- **Short-Term Memory:** Uses LangGraph Checkpointers to maintain conversation state across multiple turns.
- **Tool Augmentation:** Stella can perform real-time math using a custom `robust_calculator` tool.
- **Witty Persona:** Configured with a distinct system personality.
- **High Performance:** Powered by Gemini 2.5 Flash for sub-second response times.

## 🛠️ Tech Stack
- **Language:** Python 3.12+
- **Orchestration:** LangGraph (Stateful Agents)
- **Model:** Google Gemini 2.5 Flash
- **Environment:** `uv` for lightning-fast dependency management

## 📦 Setup
1. Clone the repo.
2. Create a `.env` file with your `GOOGLE_API_KEY`.
3. Install dependencies:
   ```bash
   uv sync