# 🚀 Auto Research Debate Skill

### 🧠 Multi-Agent AI Debate System for Deep Reasoning

<p align="center">
  <img src="https://img.shields.io/badge/AI-Multi--Agent-blueviolet" />
  <img src="https://img.shields.io/badge/LLM-Reasoning-critical" />
  <img src="https://img.shields.io/badge/License-MIT-green" />
  <img src="https://img.shields.io/badge/Status-Experimental-orange" />
</p>

---

## 🎬 Demo

<p align="center">
  <img src="docs/demo.gif" width="700"/>
</p>

> ⚡ Pro vs Con vs Judge — autonomous debate generating research-grade insights.

---

## ✨ Why This Project?

Most AI agents **answer**.
This system makes AI **argue, challenge, and think**.

👉 Instead of one-shot responses, you get:

* Structured reasoning
* Competing perspectives
* A synthesized judgment

---

## 🧠 Core Idea

```
AI doesn't think better alone.
It thinks better when it disagrees with itself.
```

This project simulates **intellectual conflict** to produce higher-quality outputs.

---

## ⚙️ Features

### 🤖 Multi-Agent Debate

* 🟢 **Pro Agent** — defends the idea
* 🔴 **Con Agent** — attacks the idea
* ⚖️ **Judge Agent** — evaluates both

---

### 🔁 Iterative Reasoning

* Multi-round debates
* Arguments evolve over time
* Increasing depth per iteration

---

### 🧠 Memory-Aware

* Agents remember previous rounds
* Context-aware rebuttals
* No shallow repetition

---

### 📊 Structured Output

```md
## Topic
Is AGI achievable within 10 years?

## Pro Arguments
...

## Con Arguments
...

## Judge Verdict
...
```

---

## 🖼️ Architecture

<p align="center">
  <img src="docs/architecture.png" width="750"/>
</p>

---

## 🚀 Quick Start

```bash
git clone https://github.com/yourname/auto-research-debate-skill.git
cd auto-research-debate-skill
pip install -r requirements.txt
python main.py
```

---

## 🧪 Example

```python
from auto_research_agent import DebateSystem

system = DebateSystem()

result = system.run(
    topic="Should AI be open-source?",
    rounds=3
)

print(result)
```

---

## 📂 Project Structure

```
auto-research-debate-skill/
├── auto_research_agent/
│   ├── agents/      # Pro / Con / Judge
│   ├── core/        # Debate engine
│   ├── outputs/     # Report generator
│   └── main.py
```

---

## 🧩 Extensible Design

Plug and play:

* 🧠 Swap LLM providers (OpenAI, local models, etc.)
* 🧪 Add new agents (Critic, Philosopher, Scientist)
* 🔎 Integrate tools (search, RAG, code execution)

---

## 🔥 Use Cases

* AI alignment research
* Startup idea validation
* Policy analysis
* Academic reasoning
* Product decision debates

---

## 🗺️ Roadmap

* [ ] 🌐 Web UI (interactive debate)
* [ ] 📊 Debate visualization graphs
* [ ] 🔎 Tool-augmented agents (RAG + search)
* [ ] 🧠 Long-term memory support
* [ ] ⚡ Parallel debates

---

## 🤝 Contributing

PRs are welcome.

If you have ideas to make AI argue smarter — jump in.

---

## ⭐ Star This Repo

If you think this is cool:

👉 Give it a ⭐
👉 Share it
👉 Build on it

---

## 📄 License

MIT License
