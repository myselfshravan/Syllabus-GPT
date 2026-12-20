<div align="center">

# 📚 Syllabus GPT

**Your entire engineering syllabus, turned into an on-demand Claude tutor.**

Pick a subject, pick a unit, pick a study mode, and get a syllabus-grounded explanation, solved problems, a study schedule or memory tricks, streamed live from Claude Opus 5.5.

[![CI](https://github.com/myselfshravan/Syllabus-GPT/actions/workflows/ci.yml/badge.svg)](https://github.com/myselfshravan/Syllabus-GPT/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Claude](https://img.shields.io/badge/Claude_Opus_5.5-CC785C?logo=anthropic&logoColor=white)

</div>

---

## Why it's cool

Generic chatbots answer whatever they feel like. Syllabus GPT answers **your exam**. Every question is pinned to the exact unit text from the university syllabus, so the answer covers what will actually be examined, in the order it is taught.

- **4 core CS subjects, 20 units**: Data Communication & Networking, Design & Analysis of Algorithms, Artificial Intelligence, Operating Systems.
- **8 one-click study modes**: topic breakdown, full unit walkthrough, topic explanations, simplify with analogies, real-world examples, a personalised study schedule, memorisation techniques, or your own question.
- **Grounded answers**: the unit's syllabus goes with every request, and the tutor is told to stay in scope and to show step-by-step solutions where the syllabus says "with problems to solve".
- **Live streaming** from Claude Opus 5.5, with a server-side refusal fallback.
- Built in 2023 on `claude-1`, one of the first Claude apps out there, and rebuilt on today's Messages API.

## How it works

```mermaid
flowchart LR
    S[Pick subject] --> U[Pick unit]
    U --> G[Pick study mode]
    G --> P[Editable prompt<br/>pre-filled with unit topics]
    P -->|Ask the AI| B[build_user_message<br/>subject + unit + syllabus + question]
    B --> C[(Claude Opus 5.5<br/>Messages API, streaming)]
    C -->|tokens| R[Markdown answer<br/>streams into the page]
```

| File | Role |
|---|---|
| `syllabus.py` | Syllabus data, study-mode templates, system prompt, prompt builders (pure Python, fully tested) |
| `syllabus_bot.py` | Streamlit UI and the streaming Claude call |
| `tests/` | Unit tests for every subject/unit/mode, plus a headless Streamlit `AppTest` of the UI |

## Quickstart

```sh
git clone https://github.com/myselfshravan/Syllabus-GPT.git
cd Syllabus-GPT
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...      # or: cp .streamlit/secrets.toml.example .streamlit/secrets.toml
streamlit run syllabus_bot.py
```

Open http://localhost:8501, choose a subject and unit, and hit **Ask the AI**.

Run the tests: `pip install -r requirements-dev.txt && ruff check . && pytest -q`

Want to use a different model? Set `SYLLABUS_GPT_MODEL`.

**Add your own syllabus:** add an entry to `subjects` and `syllabus_dict` in `syllabus.py`. The tests check that every unit renders for every study mode.

## Tech stack

Python · Streamlit · Anthropic Python SDK (Messages API, streaming, `output_config.effort`, server-side fallbacks) · Claude Opus 5.5 · pytest · ruff · GitHub Actions

## License

MIT © Shravan Revanna
