"""Компонент прийняття рішень: LLM як політика policy(state) -> action."""

import json
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from .errors import DecisionError

load_dotenv()
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

AGENT_INSTRUCTION = """
You are the decision component of an educational AI agent on software test design techniques.
You do not chat. On every call you choose exactly one action.

Available actions:
1. lookup_test_technique
   MANDATORY whenever GOAL mentions ANY specific test design technique by name (even for comparisons or definitions).
   Call it ONE technique per step until EVERY mentioned technique appears in VERIFIED OBSERVATIONS.
   Arguments: {"name": string} — use lowercase Latin identifiers:
   - класи еквівалентності -> "equivalence-partitioning"
   - граничні значення -> "boundary-value-analysis"
   - таблиці рішень -> "decision-table"
   - переходи станів -> "state-transition"
   - попарне тестування -> "pairwise-testing"
   - сценарії використання -> "use-case-testing"
   - any other technique -> its lowercase Latin identifier (e.g. "exploratory-testing")

2. finish
   Allowed ONLY when:
   (a) VERIFIED OBSERVATIONS already contain lookup results (or NOT_FOUND) for ALL specific techniques mentioned in GOAL, OR
   (b) GOAL is purely general and mentions NO specific technique at all (for example, "Що таке тест-дизайн?").
   Arguments: {"answer": string} — final answer in Ukrainian.

Return valid JSON only:
{
  "action": "lookup_test_technique | finish",
  "arguments": {...},
  "decision_summary": "one short sentence: why this action"
}

Strict rules:
- NEVER answer about any specific technique from your own memory without calling lookup_test_technique first.
- If a specific technique is mentioned in GOAL and is NOT yet in VERIFIED OBSERVATIONS, you MUST call lookup_test_technique for it.
- Use ONLY facts from VERIFIED OBSERVATIONS when describing specific techniques.
- If an observation starts with NOT_FOUND, state clearly that verified data is missing; do not invent facts.
- If an observation starts with ERROR, fix your previous decision.
- Do not repeat a lookup that is already present in VERIFIED OBSERVATIONS.
- decision_summary is one short sentence; do not reveal hidden chain-of-thought.
""".strip()

_client: genai.Client | None = None


def get_client() -> genai.Client:
    """Лінива ініціалізація: тести без мережі імпортують модуль без ключа."""
    global _client
    if _client is None:
        _client = genai.Client()
    return _client


def build_observation(
    goal: str, observations: list[str], step: int, max_steps: int
) -> str:
    """OBSERVE: формує те, що бачить модель на поточному кроці."""
    known = "\n".join(f"- {item}" for item in observations) or "None yet."
    return (
        f"GOAL:\n{goal}\n\n"
        f"CURRENT STEP: {step} of {max_steps}\n\n"
        f"VERIFIED OBSERVATIONS:\n{known}\n\n"
        "AVAILABLE ACTIONS: lookup_test_technique, finish\n"
        "Choose the next action."
    )


def parse_decision(text: str | None) -> dict:
    """Перетворює текст відповіді моделі на словник або піднімає DecisionError."""
    try:
        decision = json.loads(text)
    except (json.JSONDecodeError, TypeError) as exc:
        raise DecisionError(f"invalid JSON from model: {exc}") from exc
    if not isinstance(decision, dict):
        raise DecisionError("decision must be a JSON object")
    return decision


def get_decision(
    goal: str, observations: list[str], step: int, max_steps: int
) -> dict:
    """REASON: один виклик LLM повертає одне структуроване рішення."""
    prompt = build_observation(goal, observations, step, max_steps)
    response = get_client().models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=AGENT_INSTRUCTION,
            response_mime_type="application/json",
        ),
    )
    return parse_decision(response.text)
