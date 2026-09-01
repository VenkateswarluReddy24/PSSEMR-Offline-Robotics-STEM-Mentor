# ================== PSSEMR Tholahunse, Karnataka ==================
# Offline retrieval engine for the Robotics & STEM mentor.
# No internet, no model download: pure fuzzy + keyword matching over knowledge.json.

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

try:
    from rapidfuzz import fuzz
except ImportError:  # graceful offline fallback
    fuzz = None

KNOWLEDGE_FILE = Path(__file__).resolve().parent / "knowledge.json"

STOP_WORDS = {
    "a", "an", "and", "are", "can", "do", "does", "for", "how", "i", "in", "is",
    "it", "me", "my", "of", "on", "please", "tell", "that", "the", "to", "use",
    "used", "we", "what", "when", "where", "which", "why", "with", "you", "your",
}

SYNONYMS: dict[str, set[str]] = {
    "arduino": {"uno", "nano", "microcontroller board", "development board"},
    "microcontroller": {"controller", "mcu", "chip", "processor"},
    "ide": {"editor", "software", "arduino software"},
    "sketch": {"program", "code", "arduino code"},
    "setup": {"start", "initialize", "initialise", "begin"},
    "loop": {"repeat", "forever", "continuous", "again"},
    "pinmode": {"pin mode", "set pin", "configure pin"},
    "digitalwrite": {"digital write", "turn on", "turn off", "high low", "output"},
    "digitalread": {"digital read", "read pin", "input value"},
    "analogread": {"analog read", "sensor value", "adc"},
    "delay": {"wait", "pause", "timer", "sleep"},
    "variable": {"value", "storage", "data store"},
    "if": {"condition", "decision", "check"},
    "for loop": {"repeat fixed", "iteration", "iterate"},
    "while loop": {"repeat condition", "conditional loop"},
    "function": {"method", "routine", "block"},
    "constant": {"fixed value", "define", "unchanged"},
    "comments": {"comment", "notes", "explain code"},
    "serial monitor": {"serial", "monitor", "print", "println", "debug output"},
    "baud rate": {"baud", "communication speed", "serial speed"},
    "led": {"light", "bulb", "lamp"},
    "blink": {"flash", "toggle", "on off"},
    "button": {"switch", "push button", "press"},
    "traffic light": {"signal", "traffic signal", "red yellow green"},
    "pwm": {"fade", "brightness", "analogwrite", "analog write"},
    "buzzer": {"beep", "sound", "alarm"},
    "sensor": {"detector", "detect", "input device"},
    "ultrasonic": {"distance", "hc-sr04", "sonar"},
    "ldr": {"light sensor", "photoresistor", "light dependent resistor"},
    "ir": {"infrared", "obstacle", "proximity"},
    "dht11": {"temperature sensor", "humidity sensor", "dht"},
    "dc motor": {"motor", "wheel motor", "rotating motor"},
    "servo": {"servo motor", "angle motor", "controlled motor"},
    "motor driver": {"driver", "l298n", "h bridge", "motor module"},
    "battery": {"cell", "power source", "external power"},
    "voltage": {"volt", "v", "potential difference"},
    "current": {"amp", "amps", "amperes", "electric flow"},
    "resistor": {"ohm", "resistance", "current limiter"},
    "breadboard": {"prototype board", "solderless board"},
    "esp32": {"wifi board", "bluetooth board", "iot board"},
    "iot": {"internet of things", "connected devices", "smart devices"},
    "robot": {"robotics", "bot", "machine"},
    "chatbot": {"bot", "assistant", "conversational ai"},
    "ai": {"artificial intelligence", "machine learning", "ml"},
}

CATEGORY_META: dict[str, dict[str, str]] = {
    "basics": {"label": "Foundations", "icon": "🧱", "blurb": "Boards, IDE and the vocabulary every builder needs."},
    "programming": {"label": "Programming", "icon": "💻", "blurb": "Variables, loops, conditions and functions in C++."},
    "electronics": {"label": "Electronics", "icon": "⚡", "blurb": "Voltage, current, resistors and safe circuit design."},
    "sensors": {"label": "Sensors", "icon": "📡", "blurb": "Let the machine see, hear, feel and measure."},
    "motors": {"label": "Motors & Motion", "icon": "⚙️", "blurb": "Drivers, servos and turning code into movement."},
    "power": {"label": "Power Systems", "icon": "🔋", "blurb": "Batteries, regulators and reliable supply design."},
    "esp32": {"label": "ESP32 & IoT", "icon": "🌐", "blurb": "Wi-Fi, Bluetooth and cloud-connected projects."},
    "robotics": {"label": "Robotics", "icon": "🤖", "blurb": "Chassis, line followers and autonomous behaviour."},
    "ai_chatbot": {"label": "AI & Chatbots", "icon": "🧠", "blurb": "How offline assistants think and answer."},
    "projects": {"label": "Projects", "icon": "🚀", "blurb": "End-to-end builds for exhibitions and labs."},
}

DEFAULT_META = {"label": "STEM", "icon": "✨", "blurb": "Robotics and STEM learning cards."}

CATEGORY_COACHING: dict[str, dict[str, str]] = {
    "basics": {"badge": "Foundation Builder", "takeaway": "Master the basics and every later project becomes easier to debug."},
    "programming": {"badge": "Code Thinking", "takeaway": "Programming is teaching the board how to think, step by step."},
    "electronics": {"badge": "Circuit Sense", "takeaway": "Understand the circuit first; the code only controls what the wiring allows."},
    "sensors": {"badge": "Sense the World", "takeaway": "A robot becomes intelligent only when it senses its environment correctly."},
    "motors": {"badge": "Movement Systems", "takeaway": "Without motors and drivers a robot can think but never move."},
    "power": {"badge": "Power Architecture", "takeaway": "Good power planning is the hidden secret behind reliable robots."},
    "esp32": {"badge": "Connected Systems", "takeaway": "Add connectivity and a simple project becomes an IoT product."},
    "robotics": {"badge": "Systems Integrator", "takeaway": "Robotics is sensing, deciding and acting working as one loop."},
    "ai_chatbot": {"badge": "AI Explorer", "takeaway": "An offline assistant proves that good design beats a big model."},
    "projects": {"badge": "Project Engineer", "takeaway": "Finished projects teach more than a hundred unfinished ideas."},
}

DEFAULT_COACHING = {"badge": "STEM Insight", "takeaway": "Theory, code and hardware together make learning stick."}


# ------------------------------------------------------------------ helpers
def normalize_text(text: str) -> str:
    cleaned = (text or "").casefold().strip()
    cleaned = re.sub(r"[^a-z0-9+#\-\s]", " ", cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()


def tokenize(text: str) -> set[str]:
    return {word for word in normalize_text(text).split() if word and word not in STOP_WORDS}


def expand_query(text: str) -> str:
    normalized = normalize_text(text)
    expansions = [normalized]
    for canonical, aliases in SYNONYMS.items():
        terms = {canonical, *aliases}
        if any(re.search(rf"\b{re.escape(normalize_text(term))}\b", normalized) for term in terms):
            expansions.append(canonical)
            expansions.extend(aliases)
    return normalize_text(" ".join(expansions))


def category_meta(category: str) -> dict[str, str]:
    return CATEGORY_META.get(category, {**DEFAULT_META, "label": category.replace("_", " ").title()})


def coaching_for(category: str) -> dict[str, str]:
    return CATEGORY_COACHING.get(category, DEFAULT_COACHING)


# ------------------------------------------------------------------ model
@dataclass
class Card:
    """One learning card from knowledge.json, with every authored field kept."""

    category: str
    question: str
    answer: str = ""
    code: str = ""
    level: str = "Beginner"
    keywords: list[str] = field(default_factory=list)
    intent: list[str] = field(default_factory=list)
    simple_explanation: str = ""
    real_world_example: str = ""
    activity: str = ""
    related_questions: list[str] = field(default_factory=list)
    fun_fact: str = ""
    learning_outcomes: list[str] = field(default_factory=list)

    normalized_question: str = ""
    expanded_question: str = ""
    search_text: str = ""
    tokens: set[str] = field(default_factory=set)
    intent_texts: list[str] = field(default_factory=list)

    @property
    def icon(self) -> str:
        return category_meta(self.category)["icon"]

    @property
    def category_label(self) -> str:
        return category_meta(self.category)["label"]


def _as_list(value: Any) -> list[str]:
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]
    if isinstance(value, str) and value.strip():
        return [value.strip()]
    return []


def load_cards(path: Path = KNOWLEDGE_FILE) -> tuple[list[Card], str]:
    """Read knowledge.json into Card objects. Returns (cards, error_message)."""
    if not path.exists():
        return [], f"Knowledge file not found: {path}"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        return [], f"knowledge.json has invalid JSON: {error}"
    if not isinstance(data, dict):
        return [], "knowledge.json must contain a dictionary of topics."

    cards: list[Card] = []
    for category, entries in data.items():
        if not isinstance(entries, dict):
            continue
        for question, payload in entries.items():
            if not isinstance(payload, dict):
                continue
            card = Card(
                category=category,
                question=question,
                answer=str(payload.get("answer", "")).strip(),
                code=str(payload.get("code", "") or "").strip(),
                level=str(payload.get("level", "Beginner") or "Beginner").strip(),
                keywords=_as_list(payload.get("keywords")),
                intent=_as_list(payload.get("intent")),
                simple_explanation=str(payload.get("simple_explanation", "") or "").strip(),
                real_world_example=str(payload.get("real_world_example", "") or "").strip(),
                activity=str(payload.get("activity", "") or "").strip(),
                related_questions=_as_list(payload.get("related_questions")),
                fun_fact=str(payload.get("fun_fact", "") or "").strip(),
                learning_outcomes=_as_list(payload.get("learning_outcomes")),
            )
            bag = " ".join(
                [category, question, card.answer, card.simple_explanation,
                 " ".join(card.keywords), " ".join(card.intent), card.code]
            )
            card.normalized_question = normalize_text(question)
            card.expanded_question = expand_query(question)
            card.search_text = expand_query(bag)
            card.tokens = tokenize(bag)
            card.intent_texts = [normalize_text(item) for item in card.intent]
            cards.append(card)
    return cards, ""


# ------------------------------------------------------------------ authoring
CARD_FIELDS = (
    "answer", "simple_explanation", "real_world_example", "activity",
    "fun_fact", "code", "level", "keywords", "intent",
    "related_questions", "learning_outcomes",
)


def _read_raw(path: Path) -> tuple[dict[str, dict[str, dict[str, object]]], str]:
    if not path.exists():
        return {}, f"Knowledge file not found: {path}"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        return {}, f"knowledge.json has invalid JSON: {error}"
    if not isinstance(data, dict):
        return {}, "knowledge.json must contain a dictionary of topics."
    return data, ""


def _write_raw(data: dict[str, dict[str, dict[str, object]]], path: Path) -> str:
    """Atomic write so a power cut mid-save cannot corrupt the library."""
    backup = path.with_suffix(".json.bak")
    temporary = path.with_suffix(".json.tmp")
    try:
        if path.exists():
            backup.write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
        temporary.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
        temporary.replace(path)
    except OSError as error:
        return f"Could not save knowledge.json: {error}"
    return ""


def save_card(
    category: str,
    question: str,
    payload: dict[str, object],
    original_question: str = "",
    original_category: str = "",
    path: Path = KNOWLEDGE_FILE,
) -> str:
    """Insert or update one card in knowledge.json. Returns an error message, or ''."""
    category = (category or "").strip()
    question = (question or "").strip()
    if not category:
        return "Choose a topic track."
    if not question:
        return "The question cannot be empty."
    if not str(payload.get("answer", "")).strip():
        return "The detailed answer cannot be empty."

    data, error = _read_raw(path)
    if error:
        return error

    previous_question = (original_question or "").strip()
    previous_category = (original_category or category).strip()
    is_rename = bool(previous_question) and (previous_question != question or previous_category != category)
    existing = data.get(category, {})
    if question in existing and (not previous_question or is_rename):
        return f"“{question}” already exists in {category_meta(category)['label']}."

    if previous_question and previous_category in data:
        data[previous_category].pop(previous_question, None)
        if not data[previous_category]:
            data.pop(previous_category)

    entry = {key: payload[key] for key in CARD_FIELDS if key in payload}
    data.setdefault(category, {})[question] = entry
    return _write_raw(data, path)


def delete_card(category: str, question: str, path: Path = KNOWLEDGE_FILE) -> str:
    data, error = _read_raw(path)
    if error:
        return error
    if category not in data or question not in data[category]:
        return "That card is no longer in the library."
    data[category].pop(question)
    if not data[category]:
        data.pop(category)
    return _write_raw(data, path)


# ------------------------------------------------------------------ scoring
def _ratio(left: str, right: str) -> float:
    """Plain similarity. WRatio is avoided on purpose: its built-in partial
    matching gives almost every short card question the same inflated score."""
    if fuzz is not None:
        return float(fuzz.ratio(left, right))
    return SequenceMatcher(None, left, right).ratio() * 100


def _token_set(left: str, right: str) -> float:
    if fuzz is not None:
        return float(fuzz.token_set_ratio(left, right))
    return SequenceMatcher(None, left, right).ratio() * 100


def _token_sort(left: str, right: str) -> float:
    if fuzz is not None:
        return float(fuzz.token_sort_ratio(left, right))
    return SequenceMatcher(None, left, right).ratio() * 100


def _partial(left: str, right: str) -> float:
    if fuzz is not None:
        return float(fuzz.partial_ratio(left, right))
    return SequenceMatcher(None, left, right).ratio() * 100


def keyword_score(query_tokens: set[str], card_tokens: set[str]) -> float:
    if not query_tokens or not card_tokens:
        return 0.0
    overlap = len(query_tokens & card_tokens)
    coverage = overlap / len(query_tokens)
    density = overlap / len(card_tokens)
    return coverage * 82 + density * 18


def score_card(query: str, card: Card) -> float:
    """Blend question similarity, authored intent phrases and keyword coverage.

    Matching is deliberately anchored on the question and its intent phrases:
    scoring against the whole answer text makes short queries match everything.
    """
    raw_tokens = tokenize(query)
    expanded = expand_query(query)
    query_tokens = tokenize(expanded)

    normalized_query = normalize_text(query)
    question_score = max(
        _ratio(expanded, card.expanded_question),
        _token_sort(expanded, card.expanded_question) * 0.98,
    )
    # Partial matching only helps when the user typed a fragment of the question;
    # otherwise every short card question scores high against a long query.
    if len(normalized_query) <= len(card.normalized_question):
        question_score = max(question_score, _partial(normalized_query, card.normalized_question) * 0.9)

    intent_score = 0.0
    for phrase in card.intent_texts:
        intent_score = max(intent_score, _ratio(expanded, phrase), _token_sort(expanded, phrase) * 0.97)

    keyword_tokens: set[str] = set()
    for word in card.keywords:
        keyword_tokens |= tokenize(word)

    # Coverage rewards answering everything the user asked; specificity stops a
    # broad card ("What is a sensor?") from beating a precise one.
    target_tokens = tokenize(card.question) | keyword_tokens
    overlap_score = 0.0
    if raw_tokens and target_tokens:
        shared = raw_tokens & target_tokens
        coverage = len(shared) / len(raw_tokens)
        specificity = len(shared) / len(target_tokens)
        overlap_score = coverage * 74 + specificity * 24

    body_score = keyword_score(query_tokens, card.tokens) * 0.72

    score = max(question_score, intent_score * 0.99, overlap_score, body_score)

    # Nothing the user typed appears in the card: keep off-topic questions honest.
    if query_tokens and target_tokens and not (query_tokens & target_tokens):
        score = min(score, 50.0)

    # Every typed word is present in the question or its keywords: near-certain hit.
    if raw_tokens and raw_tokens <= target_tokens:
        score = max(score, 88.0 + min(8.0, 2.0 * len(raw_tokens)))
    return min(score, 100.0)


@dataclass
class SearchResult:
    card: Card
    score: float


class TutorEngine:
    """Offline question answering over the robotics knowledge base."""

    STRONG = 72.0
    USEFUL = 52.0

    def __init__(self, cards: list[Card]) -> None:
        self.cards = cards
        self.by_question = {card.question: card for card in cards}
        self.by_normalized = {card.normalized_question: card for card in cards}
        self.categories: dict[str, list[Card]] = {}
        for card in cards:
            self.categories.setdefault(card.category, []).append(card)

    # -------------------------------------------------------------- queries
    def search(self, query: str, limit: int = 5, category: str | None = None) -> list[SearchResult]:
        pool = self.categories.get(category, []) if category else self.cards
        results = [SearchResult(card, score_card(query, card)) for card in pool]
        results.sort(key=lambda item: item.score, reverse=True)
        return results[:limit]

    def answer(self, query: str, category: str | None = None) -> dict[str, Any]:
        """Return {status, card, suggestions, score} for a user question."""
        cleaned = normalize_text(query)
        if not cleaned:
            return {"status": "empty", "card": None, "suggestions": [], "score": 0.0}

        if cleaned in self.by_normalized:
            card = self.by_normalized[cleaned]
            others = [item.card for item in self.search(query, limit=4) if item.card is not card]
            return {"status": "exact", "card": card, "suggestions": others[:3], "score": 100.0}

        results = self.search(query, limit=6, category=category)
        if not results:
            return {"status": "unknown", "card": None, "suggestions": [], "score": 0.0}

        best = results[0]
        exact = cleaned == best.card.normalized_question or cleaned in best.card.intent_texts
        suggestions = [item.card for item in results[1:5]]

        if exact or best.score >= self.STRONG:
            return {"status": "exact" if exact else "match", "card": best.card,
                    "suggestions": suggestions, "score": best.score}
        if best.score >= self.USEFUL:
            return {"status": "unsure", "card": best.card,
                    "suggestions": [item.card for item in results[:4]], "score": best.score}
        return {"status": "unknown", "card": None,
                "suggestions": [item.card for item in results[:4]], "score": best.score}

    def related_cards(self, card: Card, limit: int = 3) -> list[Card]:
        picked: list[Card] = []
        for question in card.related_questions:
            match = self.by_question.get(question)
            if match is None:
                found = self.search(question, limit=1)
                match = found[0].card if found and found[0].score >= 70 else None
            if match and match.question != card.question and match not in picked:
                picked.append(match)
        for sibling in self.categories.get(card.category, []):
            if len(picked) >= limit:
                break
            if sibling.question != card.question and sibling not in picked:
                picked.append(sibling)
        return picked[:limit]

    # -------------------------------------------------------------- stats
    @property
    def total_cards(self) -> int:
        return len(self.cards)

    @property
    def total_categories(self) -> int:
        return len(self.categories)

    @property
    def total_code_samples(self) -> int:
        return sum(1 for card in self.cards if card.code)

    @property
    def total_activities(self) -> int:
        return sum(1 for card in self.cards if card.activity)
