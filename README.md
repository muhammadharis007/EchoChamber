# 🗣️ EchoChamber: Multi-Agent Conversation Simulator

> **"I wanted to simulate my group chat to see if AI could replicate our inside jokes. It worked a little too well."**

![Python](https://img.shields.io/badge/Python-3.9%2B-blue) ![Gemini API](https://img.shields.io/badge/AI-Google%20Gemini-orange) ![Flask](https://img.shields.io/badge/Backend-Flask-green)

**EchoChamber** is a Python framework for orchestrating **Multi-Agent Large Language Model (LLM) Systems**. Unlike standard chatbots, this system manages complex social dynamics, weighted conversational turns, and "hive mind" context injection to create frighteningly realistic group chat simulations.

This project started as an attempt to simulate my own WhatsApp group chat using years of history. Because the result was too accurate (and personal) to share, I have refactored the code into this clean, privacy-focused framework that anyone can use to build their own simulations—whether it's historical figures or their own friend group.

---

## 🚀 Key Features

*   **🧠 Global Context Injection (The "Hive Mind"):** You can feed a raw text file (e.g., entire chat logs, world-building lore) into the system. Every agent reads this before speaking, allowing them to reference inside jokes, past events, and shared knowledge.
*   **⚖️ Weighted Orchestration Algorithm:** It’s not just random turns. The system decides who speaks next based on:
    *   **Silence Penalties:** Quiet agents get annoyed and speak up.
    *   **Mention Heat:** If "Alice" is mentioned, her probability of replying spikes.
    *   **The 'Tag' Buff:** Tagging an agent (`@Bob`) forces an immediate response.
*   **🎭 Deep Persona Injection:** Supports detailed system prompts to capture linguistic nuances and slang.
*   **⚡ Lightweight UI:** A clean, WhatsApp-style web interface (Flask + Vanilla JS).

---

## 🛠️ Installation

1.  **Clone the repository**
    ```bash
    git clone https://github.com/yourusername/EchoChamber.git
    cd EchoChamber
    ```

2.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up API Keys**
    *   Create a `.env` file in the root directory.
    *   Add your Google Gemini API key.
    ```env
    API_KEY_1=your_google_api_key_here
    # You can map different keys to different agents in app.py if needed
    ```

4.  **Run the Simulation**
    ```bash
    python app.py
    ```
    Open `http://127.0.0.1:5000` in your browser.

---

## 🧬 How to Create Your Own Simulation

You can run this in two modes: **Scenario Mode** (Historical/Fictional characters) or **Clone Mode** (Simulating real friends).

### Mode A: Historical / Fictional Characters (Default)
1.  Open `config.json`.
2.  Edit the `agents` list. Give them a name, a picture path, and a description.
3.  **Example:** The repo comes pre-loaded with a "Time Travel" scenario (Newton vs. Genghis Khan).

### Mode B: Cloning Real People (The "Ghost" Protocol)
*Warning: This creates frighteningly accurate simulations. Use responsibly.*

To simulate real friends, you need to feed the LLM their **linguistic DNA**.

1.  **Prepare the Context:**
    *   Export your WhatsApp/Discord chat history to a text file.
    *   Paste the raw text into `data/shared_history.txt`.
    *   *Note: This file is ignored by git, so your secrets stay local.*

2.  **Analyze Personas:**
    *   Ask an LLM (ChatGPT/Gemini) to analyze a specific friend's messages from your logs and write a "System Persona" for them.
    *   Paste that description into `config.json` under the `prompt` field for that agent.

3.  **Run:**
    *   The system will now inject the `shared_history.txt` into every agent's context window, allowing them to remember things that happened years ago.

---

## ⚙️ Configuration (`config.json`)

You can tweak the social dynamics of the group chat here:

"probability_modifiers": {
    "silence_weight_factor": 0.05,  // Higher = Quiet people talk more
    "mention_bump": 0.5,            // Higher = People reply faster when talked about
    "tag_buff_weight": 50.0,        // The force of a @Tag
    "last_speaker_debuff": 0.5      // Lower = Prevents one person from monologuing
}

## 📜 License
MIT License. Free to use for research, shitposting, and creating digital twins.
