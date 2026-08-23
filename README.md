# Vulnerability Detection in AI-Generated Code (Multi-LLM Study)

A research-style tool measuring how often LLMs generate Python code with
security vulnerabilities, whether an automated fix-reprompt strategy
reduces that rate, and how models compare against each other.

## Motivation
Studies (e.g., Pearce et al. on GitHub Copilot) found a large share of
LLM-generated code contains exploitable flaws — SQL injection, command
injection, hardcoded secrets, insecure deserialization, SSRF, XXE, and
more. This project builds a reproducible pipeline to measure that
problem across models and test a simple mitigation.

## Pipeline
1. **Prompts** (`prompts.py`) — 50 security-sensitive coding tasks across
   7 categories: auth, injection, file/path handling, deserialization,
   secrets/crypto, web/SSRF, and general data handling.
2. **Multi-model generation** (`llm_clients.py`) — code is generated with
   Gemini and/or Groq (Llama 3.3 70B) through a unified interface; add
   more models by extending this file.
3. **Static analysis** — each snippet is scanned with **Bandit** and
   findings are mapped to readable categories (`cwe_map.py`), e.g.
   "SQL Injection", "Hardcoded Password", "Subprocess with shell=True".
4. **Automated fix loop** — flagged snippets are re-prompted with the
   detected issues and re-scanned to measure improvement.
5. **Report** — `run_eval.py` produces:
   - `results.csv` — full per-snippet data
   - `REPORT.md` — per-model before/after vulnerability rates
   - `vulnerability_categories.png` — top vulnerability types found
   - `before_after_comparison.png` — fix effectiveness by model

## Run it
```bash
pip install google-generativeai groq bandit pandas matplotlib
export GEMINI_API_KEY=your_key_here
export GROQ_API_KEY=your_key_here   # optional, enables model comparison
python run_eval.py
```
Works with just one key set if you only want to test a single model.

## Skills demonstrated
Python, multi-LLM API integration, static analysis (Bandit), CWE-aware
vulnerability classification, prompt engineering, automated evaluation
pipelines, data analysis and visualization (pandas, matplotlib), secure
software development practices.

## Possible extensions
- Add GPT/Claude for a 3-model comparison
- Support JS/Java via Semgrep for cross-language analysis
- Track fix success/failure by vulnerability category, not just overall