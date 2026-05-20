# 🚀 AutoResearch-Agent

> Multi-Agent Debate System for Research-Level Reasoning

---

## ✨ What is this?

AutoResearch-Agent is a lightweight AI system that simulates **how researchers think**.

Instead of a single response, multiple agents:

* Argue (Pro vs Con)
* Rebut across rounds
* Build on memory
* Produce structured insights

👉 This enables **deeper reasoning than standard LLM pipelines**

---

## 🔥 Demo

```bash
python main.py --task "Is AGI achievable?" --rounds 3
```

---

## 📄 Output

The system generates a structured research report:

* `outputs/debate_report.md`

---

## 📄 Example Output (excerpt)

```markdown
## PRO
Scaling LLMs leads to emergent capabilities...

## CON
Scaling alone is inefficient and lacks true reasoning...

## FINAL INSIGHT
Future research should combine efficiency with new paradigms...
```

---

## 🧠 How it works

```
        Memory
          │
   ┌──────▼──────┐
   │ Debate Loop │
   │             │
   │  Pro ↔ Con  │  (multi-round)
   └──────┬──────┘
          │
       Judge
```

* **Pro Agent** → builds arguments
* **Con Agent** → critiques & finds weaknesses
* **Memory** → stores debate history
* **Judge** → synthesizes final insights

---

## 🚀 Installation

```bash
git clone https://github.com/yourname/auto-research-agent
cd auto-research-agent
pip install -r requirements.txt
```

Set API key:

```bash
export OPENAI_API_KEY=your_key_here
```

---

## 🧪 Usage

```bash
python main.py --task "Is scaling LLMs sustainable?" --rounds 3
```

Optional:

```bash
--rounds 5
```

---

## 🔬 Why this matters

Standard LLM workflow:

> One-shot answer → shallow reasoning

AutoResearch-Agent:

> Multi-agent debate → iterative refinement → deeper insights

This aligns with cutting-edge research in:

* Multi-Agent Systems
* Debate-based Reasoning
* Tree-of-Thought
* Deliberative AI

---

## 📊 Use Cases

* Research brainstorming
* Literature review assistance
* Idea validation
* Critical thinking augmentation
* AI reasoning experiments

---

## 🧭 Roadmap

* [ ] RAG (paper-grounded debate)
* [ ] PDF parsing (full paper reading)
* [ ] Vector memory
* [ ] Multi-agent collaboration
* [ ] Reasoning visualization

---

## ⚠️ Disclaimer

This is a research prototype.
Outputs depend on LLM quality and prompting.

---

## ⭐ Star This Repo

If you find this useful, consider giving it a ⭐

---

## 📜 License

MIT
