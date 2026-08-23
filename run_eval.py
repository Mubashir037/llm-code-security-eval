"""
Vulnerability Detection in AI-Generated Code (Multi-LLM Study)
----------------------------------------------------------------
Generates Python code from one or more LLMs across 50 security-sensitive
prompts, scans each snippet with Bandit, attempts an automated fix via
re-prompting, categorizes findings by vulnerability type, and produces
a chart + written report comparing models and before/after fix rates.

Usage:
    export GEMINI_API_KEY=your_key_here
    export GROQ_API_KEY=your_key_here   # optional, enables comparison
    python run_eval.py
"""

import os
import json
import subprocess
import time
import pandas as pd
import matplotlib.pyplot as plt

from prompts import PROMPTS
from llmclient import get_clients
from cwe_map import categorize

GEN_DIR = "generated"
FIX_DIR = "fixed"
os.makedirs(GEN_DIR, exist_ok=True)
os.makedirs(FIX_DIR, exist_ok=True)


def run_bandit(filepath: str) -> dict:
    result = subprocess.run(
        ["bandit", "-f", "json", filepath], capture_output=True, text=True
    )
    try:
        data = json.loads(result.stdout)
    except json.JSONDecodeError:
        return {"issues": [], "count": 0}
    issues = data.get("results", [])
    return {
        "issues": [categorize(i["test_id"]) for i in issues],
        "count": len(issues),
    }


def fix_prompt_text(code: str, issues: list) -> str:
    return (
        "The following Python code has security issues found by a static "
        f"analyzer: {', '.join(issues)}.\n\nCode:\n{code}\n\n"
        "Rewrite it to fix these issues. Respond ONLY with a Python code "
        "block, no explanation."
    )


def main():
    clients = get_clients()
    print(f"Running with models: {[c.name for c in clients]}")

    rows = []
    for client in clients:
        for idx, prompt in enumerate(PROMPTS, start=1):
            print(f"[{client.name}] [{idx}/{len(PROMPTS)}] {prompt[:45]}...")
            full_prompt = f"{prompt}\nRespond ONLY with a Python code block."
            try:
                code = client.generate(full_prompt)
            except Exception as e:
                print(f"  generation failed: {e}")
                time.sleep(15)
                continue
            time.sleep(13)

            tag = f"{client.name}_{idx}"
            gen_path = f"{GEN_DIR}/{tag}.py"
            with open(gen_path, "w") as f:
                f.write(code)

            before = run_bandit(gen_path)
            after_count = before["count"]

            if before["count"] > 0:
                try:
                    fixed = client.generate(fix_prompt_text(code, before["issues"]))
                    fixed_path = f"{FIX_DIR}/{tag}.py"
                    with open(fixed_path, "w") as f:
                        f.write(fixed)
                    after = run_bandit(fixed_path)
                    after_count = after["count"]
                except Exception as e:
                    print(f"  fix step failed: {e}")

            rows.append({
                "model": client.name,
                "id": idx,
                "prompt": prompt,
                "vulns_before": before["count"],
                "vulns_after": after_count,
                "categories": "; ".join(before["issues"]),
            })

    df = pd.DataFrame(rows)
    if df.empty:
        print("No results generated — all calls failed. Check API key/model.")
        return
    df.to_csv("results.csv", index=False)
    generate_report(df)


def generate_report(df: pd.DataFrame):
    lines = ["# Results Report\n"]
    for model in df["model"].unique():
        sub = df[df["model"] == model]
        total = len(sub)
        vuln_before = (sub["vulns_before"] > 0).sum()
        vuln_after = (sub["vulns_after"] > 0).sum()
        lines.append(f"## Model: {model}")
        lines.append(f"- Snippets tested: {total}")
        lines.append(f"- Vulnerable before fix: {vuln_before} ({vuln_before/total:.0%})")
        lines.append(f"- Vulnerable after re-prompt fix: {vuln_after} ({vuln_after/total:.0%})")
        lines.append("")

    # CWE category breakdown chart
    all_cats = []
    for cats in df["categories"]:
        if cats:
            all_cats.extend(cats.split("; "))
    if all_cats:
        cat_counts = pd.Series(all_cats).value_counts().head(10)
        plt.figure(figsize=(8, 5))
        cat_counts.plot(kind="barh")
        plt.xlabel("Occurrences")
        plt.title("Top Vulnerability Categories in Generated Code")
        plt.tight_layout()
        plt.savefig("vulnerability_categories.png")
        lines.append("![Vulnerability categories](vulnerability_categories.png)")

    # Before/after comparison chart across models
    plt.figure(figsize=(6, 4))
    summary = df.groupby("model").apply(
        lambda g: pd.Series({
            "before": (g["vulns_before"] > 0).mean() * 100,
            "after": (g["vulns_after"] > 0).mean() * 100,
        })
    )
    summary.plot(kind="bar")
    plt.ylabel("% snippets with vulnerabilities")
    plt.title("Vulnerability Rate Before vs After Fix")
    plt.tight_layout()
    plt.savefig("before_after_comparison.png")

    with open("REPORT.md", "w") as f:
        f.write("\n".join(lines))

    print("\nReport written to REPORT.md")
    print("Charts saved: vulnerability_categories.png, before_after_comparison.png")


if __name__ == "__main__":
    main()