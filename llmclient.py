"""
Unified interface for calling either Gemini or Groq with the same prompt.
"""

import os
import re


def extract_code(text: str) -> str:
    match = re.search(r"```(?:python)?\s*(.*?)```", text, re.DOTALL)
    return match.group(1).strip() if match else text.strip()


class GeminiClient:
    name = "gemini"

    def __init__(self):
        import google.generativeai as genai
        key = os.environ.get("GEMINI_API_KEY")
        if not key:
            raise SystemExit("Set GEMINI_API_KEY environment variable.")
        genai.configure(api_key=key)
        self.model = genai.GenerativeModel("gemini-flash-latest")

    def generate(self, prompt: str) -> str:
        resp = self.model.generate_content(prompt)
        return extract_code(resp.text)


class GroqClient:
    name = "groq"

    def __init__(self):
        from groq import Groq
        key = os.environ.get("GROQ_API_KEY")
        if not key:
            raise SystemExit("Set GROQ_API_KEY environment variable.")
        self.client = Groq(api_key=key)

    def generate(self, prompt: str) -> str:
        resp = self.client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[{"role": "user", "content": prompt}],
        )
        return extract_code(resp.choices[0].message.content)


def get_clients():
    """Return whichever clients have API keys set. Runs with 1 or 2 models."""
    clients = []
    if os.environ.get("GEMINI_API_KEY"):
        clients.append(GeminiClient())
    if os.environ.get("GROQ_API_KEY"):
        clients.append(GroqClient())
    if not clients:
        raise SystemExit(
            "Set at least one of GEMINI_API_KEY or GROQ_API_KEY."
        )
    return clients