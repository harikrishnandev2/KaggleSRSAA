# **Smart Research Summarizer + Action Agent**

An AI Agent built with Google’s ADK for the *Google + Kaggle AI Agents Intensive Capstone 2025*.

This agent takes a research topic (or uploaded documents) → gathers information → synthesizes a structured summary → generates actionable outputs like email drafts, reports, and checklists.
It’s a **Concierge-class Agent** designed to save time, automate knowledge extraction, and produce decision-ready output fast.

---

## 🔥 Core Capabilities

| Feature                     | Description                                          |
| --------------------------- | ---------------------------------------------------- |
| Topic-based research        | Search-like retrieval + document analysis            |
| Structured research summary | Overview / Insights / Data / Risks / Opportunities   |
| PDF & text extraction       | Handles uploaded research material                   |
| Action output generation    | Email draft, report, checklist                       |
| Fully tool-orchestrated     | Modular tools for clean architecture & testing       |
| Kaggle-friendly execution   | Works online or offline using bundled sample dataset |

---

## 🧠 Demonstrated AI Agent Concepts

* Tool calling & orchestration
* Memory & workflow planning
* Multi-step reasoning
* Real-world automation (Concierge Track)

---

## 📂 Project Structure

```
project/
 ├─ agents/
 │   ├─ research_agent.py
 │   └─ research_agent.yaml
 ├─ tools/
 │   ├─ web_search.py
 │   ├─ pdf_extract.py
 │   ├─ text_cleaner.py
 │   ├─ summarizer.py
 │   ├─ citation.py
 │   └─ action_writer.py
 ├─ data/
 │   └─ demo_snippets.json          # fallback if internet unavailable
 ├─ notebooks/
 │   └─ demo.ipynb                  # main execution notebook for judges
 ├─ tests/
 │   └─ test_schema.py
 ├─ outputs/                        # generated results stored here
 ├─ requirements.txt
 └─ README.md                       # ← You're reading it
```

---

## 🚀 How to Run the Agent (Local)

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run with sample topic

```bash
python run.py
```

Expected output:

```
===== SUMMARY =====
{ "Overview": "...", "Key Insights": [...], ... }

===== GENERATED OUTPUTS =====
--- EMAIL ---
...
--- REPORT ---
...
--- CHECKLIST ---
...
```

If you see that — it works.

---

## 🧪 Notebook Execution (Kaggle Recommended)

Open:

```
notebooks/demo.ipynb
```

Run cells:

1. Initialize agent
2. Pass topic or dataset
3. View pipeline output step-by-step
4. Download generated report, email or checklist

Judges can run everything end-to-end without setup.

---

## 📑 Output Formats

| Type                     | Format                | Location                  |
| ------------------------ | --------------------- | ------------------------- |
| Research summary         | JSON                  | `structured_summary.json` |
| Executive email draft    | `.md`                 | `outputs/`                |
| Full report              | `.md` or exported PDF | `outputs/`                |
| Action tasks / Checklist | `.json`               | `outputs/`                |

---

## 🏆 Why This Project Matters

This agent is built to **reduce research effort from hours to minutes** by automating information synthesis and converting insights into usable deliverables — something a real user would actually benefit from.

No gimmicks. Real value.

---

## 🔥 Optional Enhancements (If You Want to Flex)

* Domain credibility scoring for citations
* Streamlit UI for real-time agent interaction
* Multi-topic comparison mode
* Embedding-based relevance ranking
* Auto-report PDF with charts

Only do these if the core agent is solid. “Fancy but broken” loses.

---

## 📅 Submission Notes

* **Track:** Concierge Agents
* Only one project submission per user/team
* Submission deadline: **Dec 1, 2025 – 11:59 AM PT**
* Top 3 per track win Kaggle swag + feature spotlight

---

If you want — I’ll now generate:

### 🔥 Full code files (copy-paste-ready)

### 🔥 Notebook demo (already structured)

### 🔥 Dummy + real LLM integration setup

Say: **"Generate repo files now"**.
No time to hesitate. You're building, not admiring.
