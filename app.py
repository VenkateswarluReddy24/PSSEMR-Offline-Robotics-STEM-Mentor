# ================== PSSEMR Tholahunse, Karnataka ==================
# 🤖 Design & Technology Lab for Robotics | Offline AI STEM Mentor
# Runs fully offline: every answer comes from knowledge.json.

from __future__ import annotations

import base64
import hashlib
import hmac
import html
import json
import random
import re
from datetime import datetime

import streamlit as st

from theme import LEVEL_COLORS, build_css
from tutor_engine import (
    KNOWLEDGE_FILE,
    Card,
    TutorEngine,
    category_meta,
    coaching_for,
    delete_card,
    load_cards,
    save_card,
)

CREST_FILE = KNOWLEDGE_FILE.parent / "assets" / "pssemr_crest.png"

APP_TITLE = "PSSEMR Tholahunse · Offline Robotics & STEM Mentor"
SCHOOL = "PSSEMR Tholahunse, Karnataka"
LAB = "Design & Technology Lab for Robotics"

st.set_page_config(
    page_title=APP_TITLE,
    page_icon=str(CREST_FILE) if CREST_FILE.exists() else "🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ------------------------------------------------------------------ state
def init_state() -> None:
    defaults = {
        "messages": [],
        "dark_mode": False,
        "nav": "🤖 Ask the Tutor",
        "pending_question": None,
        "quiz_deck": [],
        "quiz_index": 0,
        "quiz_score": 0,
        "quiz_answered": False,
        "quiz_choice": None,
        "quiz_streak": 0,
        "seen_cards": set(),
        "session_start": datetime.now(),
        "studio_flash": "",
        "teacher_authenticated": False,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


init_state()


@st.cache_resource(show_spinner=False)
def get_engine() -> tuple[TutorEngine, str]:
    cards, error = load_cards()
    return TutorEngine(cards), error


ENGINE, LOAD_ERROR = get_engine()

st.markdown(build_css(st.session_state.dark_mode), unsafe_allow_html=True)


# ------------------------------------------------------------------ helpers
def esc(text: str) -> str:
    return html.escape(text or "")


def ask(question: str) -> None:
    """Queue a question so it is answered on the next run."""
    st.session_state.pending_question = question
    st.session_state.nav = "🤖 Ask the Tutor"


def push_exchange(question: str) -> None:
    question = (question or "").strip()
    if not question:
        return
    result = ENGINE.answer(question)
    card: Card | None = result["card"]
    if card is not None:
        st.session_state.seen_cards.add(card.question)
    st.session_state.messages.append({"role": "user", "text": question})
    st.session_state.messages.append(
        {
            "role": "assistant",
            "query": question,
            "status": result["status"],
            "card": card.question if card else None,
            "suggestions": [item.question for item in result["suggestions"]],
            "score": round(float(result["score"]), 1),
        }
    )


def level_color(level: str) -> str:
    return LEVEL_COLORS.get(level, "#2563eb")


def transcript_text() -> str:
    lines = [f"{SCHOOL} — {LAB}", f"Offline STEM Mentor transcript · {datetime.now():%d %b %Y, %H:%M}", ""]
    for message in st.session_state.messages:
        if message["role"] == "user":
            lines.append(f"Q: {message['text']}")
            continue
        card = ENGINE.by_question.get(message.get("card") or "")
        if card is None:
            lines.append("A: Not available in the offline knowledge base yet.\n")
            continue
        lines.append(f"A: {card.answer}")
        if card.simple_explanation:
            lines.append(f"   In simple words: {card.simple_explanation}")
        if card.real_world_example:
            lines.append(f"   Real world: {card.real_world_example}")
        if card.activity:
            lines.append(f"   Try this: {card.activity}")
        if card.code:
            lines.append("   Code:\n" + "\n".join(f"      {row}" for row in card.code.splitlines()))
        lines.append("")
    return "\n".join(lines)


# ------------------------------------------------------------------ rendering blocks
@st.cache_data(show_spinner=False)
def crest_uri() -> str:
    """The school crest, inlined so the app never needs a web request."""
    if not CREST_FILE.exists():
        return ""
    encoded = base64.b64encode(CREST_FILE.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{encoded}"


def render_masthead() -> None:
    logo = crest_uri()
    logo_html = (
        f'<img class="school-logo-main" src="{logo}" alt="PSSEMR Tholahunse, Karnataka school logo">'
        if logo
        else '<div class="school-logo-fallback" role="img" aria-label="PSSEMR Tholahunse branding fallback"><strong>PSSEMR</strong><span>Tholahunse · Karnataka</span></div>'
    )
    st.markdown(
        f"""
<div class="masthead">
  <div class="mast-logo-wrap">{logo_html}</div>
  <div class="mast-text">
    <div class="mast-kicker">DESIGN &amp; TECHNOLOGY LAB</div>
    <div class="mast-sub"><b>Tholahunse, Karnataka</b> &nbsp;·&nbsp; {esc(LAB)}</div>
  </div>
  <div class="mast-tag"><span class="live-dot"></span> Offline Lab Edition</div>
</div>
""",
        unsafe_allow_html=True,
    )


def render_hero() -> None:
    """Render the PSSEMR landing hero."""
    hero_html = f"""<div class="card hero"><div class="hero-grid"><div class="hero-copy"><div class="eyebrow"><span class="live-dot"></span>Offline AI · No internet needed</div><h1>Robotics &amp; STEM mentor that works <em>without Wi-Fi</em>.</h1><p>Built for the {LAB} at {SCHOOL}. Every answer is a structured learning card — concept, simple explanation, real-world link, hands-on activity and ready-to-upload Arduino code.</p><div class="pill-row"><div class="pill">🤖 Robotics</div><div class="pill">🔌 Arduino</div><div class="pill">📡 Sensors &amp; IoT</div><div class="pill">🧪 Activity-first</div><div class="pill">🔒 100% Offline</div></div></div><div class="hero-robot-slot"><div class="robot-wrap"><div class="robot" aria-label="Friendly PSSEMR robotics mentor"><div class="robot-face"><div class="robot-eye left"></div><div class="robot-eye right"></div><div class="robot-mouth"></div></div><div class="robot-base"></div></div></div></div></div></div>"""

    st.markdown(hero_html, unsafe_allow_html=True)
    


def render_stats() -> None:
    st.markdown(
        f"""
<div class="stats">
  <div class="stat"><div class="ico">📚</div><span>Learning cards</span><strong>{ENGINE.total_cards}</strong></div>
  <div class="stat"><div class="ico">🗂️</div><span>Topic tracks</span><strong>{ENGINE.total_categories}</strong></div>
  <div class="stat"><div class="ico">🧪</div><span>Lab activities</span><strong>{ENGINE.total_activities}</strong></div>
  <div class="stat"><div class="ico">💻</div><span>Code samples</span><strong>{ENGINE.total_code_samples}</strong></div>
</div>
""",
        unsafe_allow_html=True,
    )


def section(title: str, subtitle: str = "", badge: str = "") -> None:
    badge_html = f'<div class="badge">{esc(badge)}</div>' if badge else ""
    st.markdown(
        f"""
<div class="sec">
  <div><h2>{esc(title)}</h2>{f'<p>{esc(subtitle)}</p>' if subtitle else ''}</div>
  {badge_html}
</div>
""",
        unsafe_allow_html=True,
    )


def render_card(card: Card, key: str, show_related: bool = True, note: str = "") -> None:
    """Render one structured mini-lesson without hiding core teaching content in tabs."""
    meta = category_meta(card.category)
    coaching = coaching_for(card.category)
    level = esc(card.level or "Beginner")
    category_label = esc(meta["label"])
    coaching_badge = esc(coaching["badge"])

    st.markdown(
        f"""
<div class="lesson-card">
  <div class="lesson-head">
    <div class="lesson-head-main">
      <div class="lesson-kicker">{meta['icon']} {category_label} · {coaching_badge}</div>
      <h3>{esc(card.question)}</h3>
    </div>
    <div class="lesson-tags">
      <span class="tag level-{re.sub(r'[^a-z]+', '-', (card.level or 'beginner').lower())}">{level}</span>
      <span class="tag tag-accent">{category_label}</span>
    </div>
  </div>
</div>
""",
        unsafe_allow_html=True,
    )

    if note:
        st.markdown(f'<div class="match-note">{esc(note)}</div>', unsafe_allow_html=True)

    if card.answer:
        st.markdown('<div class="lesson-heading">📘 Core concept</div>', unsafe_allow_html=True)
        st.markdown(card.answer)

    if card.simple_explanation:
        st.markdown(
            f'<div class="lesson-section section-simple"><div class="section-label">💡 In simple words</div>{esc(card.simple_explanation)}</div>',
            unsafe_allow_html=True,
        )

    context_cols = []
    if card.real_world_example:
        context_cols.append(("🌍 Real-world connection", card.real_world_example, "section-real"))
    if card.activity:
        context_cols.append(("🧪 Try it in the lab", card.activity, "section-lab"))
    if context_cols:
        cols = st.columns(len(context_cols), gap="medium")
        for col, (title, body, css) in zip(cols, context_cols):
            with col:
                st.markdown(
                    f'<div class="lesson-section {css}"><div class="section-label">{title}</div>{esc(body)}</div>',
                    unsafe_allow_html=True,
                )

    if card.code:
        st.markdown('<div class="lesson-heading">💻 Arduino code</div>', unsafe_allow_html=True)
        st.code(card.code, language="cpp")
        safe_name = re.sub(r"[^A-Za-z0-9_-]+", "_", card.question[:40]).strip("_") or "arduino_sketch"
        st.download_button(
            "⬇️ Download sketch (.ino)",
            data=card.code,
            file_name=f"{safe_name}.ino",
            mime="text/plain",
            key=f"dl_{key}",
        )

    outcomes = card.learning_outcomes
    if outcomes:
        outcome_html = "".join(f'<li>{esc(item)}</li>' for item in outcomes)
        st.markdown(
            f'<div class="lesson-section section-outcomes"><div class="section-label">🎯 What you learn</div><ul>{outcome_html}</ul></div>',
            unsafe_allow_html=True,
        )

    if card.fun_fact:
        st.markdown(
            f'<div class="lesson-section section-fun"><div class="section-label">✨ Fun fact</div>{esc(card.fun_fact)}</div>',
            unsafe_allow_html=True,
        )

    if card.keywords:
        chips = "".join(f'<span class="keyword-chip">#{esc(word)}</span>' for word in card.keywords[:10])
        st.markdown(f'<div class="keyword-row">{chips}</div>', unsafe_allow_html=True)

    if show_related:
        related = ENGINE.related_cards(card, limit=3)
        if related:
            st.markdown('<div class="continue-title">🔁 Continue learning</div>', unsafe_allow_html=True)
            columns = st.columns(len(related))
            for column, item in zip(columns, related):
                column.button(item.question, key=f"rel_{key}_{item.question}", on_click=ask, args=(item.question,))

def render_assistant_message(message: dict, position: int) -> None:
    status = message["status"]
    card = ENGINE.by_question.get(message.get("card") or "")
    suggestions = [ENGINE.by_question[q] for q in message.get("suggestions", []) if q in ENGINE.by_question]

    if status in {"exact", "match"} and card is not None:
        note = "" if status == "exact" else f"Closest match in the offline library · confidence {message['score']}%"
        render_card(card, key=f"msg{position}", note=note)
        return

    if status == "unsure" and card is not None:
        st.markdown(
            f'<div class="callout amber"><b>Not fully sure</b>'
            f'Here is the closest learning card (confidence {message["score"]}%). '
            f'Pick a suggestion below if this is not what you meant.</div>',
            unsafe_allow_html=True,
        )
        render_card(card, key=f"msg{position}", show_related=False)
    else:
        st.markdown(
            '<div class="callout amber"><b>Not in the offline library yet</b>'
            'This question is not in knowledge.json. Add it there and it becomes instantly available — '
            'no retraining, no internet.</div>',
            unsafe_allow_html=True,
        )

    if suggestions:
        st.markdown("**💡 Did you mean:**")
        columns = st.columns(min(2, len(suggestions)))
        for number, item in enumerate(suggestions[:4]):
            columns[number % len(columns)].button(
                item.question, key=f"sug{position}_{number}", on_click=ask, args=(item.question,)
            )


# ------------------------------------------------------------------ pages
STARTERS = [
    "What is Arduino?",
    "How does an ultrasonic sensor work?",
    "How do I control a DC motor?",
    "What is PWM?",
    "What is ESP32?",
    "How does a line follower robot work?",
]


def page_tutor() -> None:
    if not st.session_state.messages:
        render_hero()
        render_stats()
        section("Start here", "Tap a starter or type your own question. Answers open as structured mini-lessons.", "Quick start")
        columns = st.columns(3)
        for number, question in enumerate(STARTERS):
            available = question if question in ENGINE.by_question else question
            columns[number % 3].button(available, key=f"starter_{number}", on_click=ask, args=(available,))
    else:
        section("Tutor session", f"{len(st.session_state.messages) // 2} question(s) answered in this session.", "Live")

    for position, message in enumerate(st.session_state.messages):
        with st.chat_message(message["role"], avatar="🧑‍🎓" if message["role"] == "user" else "🤖"):
            if message["role"] == "user":
                st.markdown(f"**{esc(message['text'])}**")
            else:
                render_assistant_message(message, position)

    typed = st.chat_input("Ask about Arduino, sensors, motors, ESP32, AI or your project…")
    if typed:
        push_exchange(typed)
        st.rerun()

def page_explorer() -> None:
    track_count = ENGINE.total_categories
    section("Topic explorer", f"Explore all {track_count} live knowledge tracks generated from the current offline library.", "Curriculum map")

    tiles = list(ENGINE.categories.items())
    for row_start in range(0, len(tiles), 3):
        columns = st.columns(3)
        for column, (category, cards) in zip(columns, tiles[row_start:row_start + 3]):
            meta = category_meta(category)
            done = sum(1 for card in cards if card.question in st.session_state.seen_cards)
            percent = int(done / len(cards) * 100) if cards else 0
            with column:
                st.markdown(
                    f"""
<div class="tile track-tile">
  <div class="track-top"><div class="ico">{meta['icon']}</div><span class="track-count">{len(cards)} cards</span></div>
  <h4>{esc(meta['label'])}</h4>
  <p>{esc(meta['blurb'])}</p>
  <div class="bar" aria-label="{percent}% explored"><i style="width:{percent}%"></i></div>
  <p class="track-progress"><b>{percent}%</b> explored · {done}/{len(cards)}</p>
</div>
""",
                    unsafe_allow_html=True,
                )
                with st.expander(f"Open {meta['label']}"):
                    for card in cards:
                        st.button(card.question, key=f"exp_{category}_{card.question}", on_click=ask, args=(card.question,))

def page_library() -> None:
    section("Knowledge library", "Search and filter the complete offline knowledge base. Preview cards without leaving the library.", f"{ENGINE.total_cards} cards")

    left, right = st.columns([2, 1])
    query = left.text_input("Search the library", placeholder="e.g. servo, PWM, obstacle robot…", label_visibility="collapsed")
    category_labels = {category_meta(name)["label"]: name for name in ENGINE.categories}
    chosen = right.selectbox("Track", ["All tracks", *category_labels.keys()], label_visibility="collapsed")
    category = category_labels.get(chosen)

    if query.strip():
        results = [item for item in ENGINE.search(query, limit=18, category=category) if item.score >= 45]
    else:
        cards = ENGINE.categories.get(category, ENGINE.cards) if category else ENGINE.cards
        results = [(card, 0.0) for card in cards[:48]]

    st.caption(f"{len(results)} card(s) shown{f' · ranked by relevance' if query.strip() else ''}")
    if not results:
        st.markdown('<div class="empty-state"><b>No matching cards</b><br>Try a broader robotics term or switch the topic track.</div>', unsafe_allow_html=True)
        return

    for number, result in enumerate(results[:48]):
        card, score = (result.card, result.score) if hasattr(result, "card") else result
        icon = category_meta(card.category)['icon']
        score_html = f'<span class="library-score">{score:.0f}% match</span>' if query.strip() else ''
        summary = card.simple_explanation or card.answer[:150]
        st.markdown(
            f"""<div class="library-row"><div><div class="library-title">{icon} {esc(card.question)}</div><div class="library-meta">{esc(card.category_label)} · {esc(card.level)} {score_html}</div><div class="library-summary">{esc(summary)}</div></div></div>""",
            unsafe_allow_html=True,
        )
        with st.expander("Open learning card", expanded=False):
            render_card(card, key=f"lib{number}", show_related=False)

def build_quiz(count: int = 8) -> list[dict]:
    pool = [card for card in ENGINE.cards if card.simple_explanation]
    random.shuffle(pool)
    deck = []
    for card in pool[:count]:
        distractors = [item.simple_explanation for item in pool if item.question != card.question]
        options = random.sample(distractors, k=min(3, len(distractors))) + [card.simple_explanation]
        random.shuffle(options)
        deck.append({"question": card.question, "options": options, "answer": card.simple_explanation,
                     "category": card.category, "card": card.question})
    return deck


def page_quiz() -> None:
    section("Quiz arena", "Instant formative assessment generated from the same knowledge base.", "Assessment")

    if not st.session_state.quiz_deck:
        st.markdown(
            '<div class="callout sky"><b>How it works</b>'
            'Eight randomly generated questions, instant feedback and a class-ready score. '
            'Perfect as a 5-minute recap at the end of a lab session.</div>',
            unsafe_allow_html=True,
        )
        if st.button("🎯 Start quiz", type="primary", key="quiz_start"):
            st.session_state.quiz_deck = build_quiz()
            st.session_state.quiz_index = 0
            st.session_state.quiz_score = 0
            st.session_state.quiz_streak = 0
            st.session_state.quiz_answered = False
            st.rerun()
        return

    deck = st.session_state.quiz_deck
    index = st.session_state.quiz_index

    if index >= len(deck):
        percent = int(st.session_state.quiz_score / len(deck) * 100)
        verdict = "Outstanding — ready to mentor others!" if percent >= 80 else (
            "Solid work — revise the tricky cards." if percent >= 50 else "Good start — revisit the topic explorer.")
        st.markdown(
            f'<div class="card"><div class="score">{st.session_state.quiz_score}<small>/ {len(deck)} correct '
            f'({percent}%)</small></div><p style="margin-top:8px">{esc(verdict)}</p></div>',
            unsafe_allow_html=True,
        )
        st.progress(percent / 100)
        if st.button("🔁 New quiz", type="primary", key="quiz_again"):
            st.session_state.quiz_deck = []
            st.rerun()
        return

    item = deck[index]
    st.progress((index) / len(deck), text=f"Question {index + 1} of {len(deck)} · Score {st.session_state.quiz_score} · Streak {st.session_state.quiz_streak}🔥")
    with st.container(border=True):
        st.markdown(f'<div class="quiz-q">{esc(item["question"])}</div>', unsafe_allow_html=True)
        choice = st.radio("Choose the best answer", item["options"], index=None, key=f"quiz_radio_{index}")

    columns = st.columns([1, 1, 3])
    if not st.session_state.quiz_answered:
        if columns[0].button("Check answer", type="primary", key=f"quiz_check_{index}") and choice is not None:
            st.session_state.quiz_answered = True
            st.session_state.quiz_choice = choice
            if choice == item["answer"]:
                st.session_state.quiz_score += 1
                st.session_state.quiz_streak += 1
            else:
                st.session_state.quiz_streak = 0
            st.rerun()
    else:
        correct = st.session_state.quiz_choice == item["answer"]
        if correct:
            st.success("Correct! " + item["answer"])
        else:
            st.error(f"Not quite. Correct answer: {item['answer']}")
        card = ENGINE.by_question.get(item["card"])
        if card and card.real_world_example:
            st.markdown(f'<div class="callout mint"><b>Remember</b>{esc(card.real_world_example)}</div>', unsafe_allow_html=True)
        if columns[0].button("Next question ➜", type="primary", key=f"quiz_next_{index}"):
            st.session_state.quiz_index += 1
            st.session_state.quiz_answered = False
            st.session_state.quiz_choice = None
            st.rerun()


NEW_TRACK = "➕ Create a new track"


def reload_engine() -> None:
    """Pick up knowledge.json edits without restarting the app."""
    get_engine.clear()


def card_payload(
    answer: str, simple: str, real: str, activity: str, fun: str, code: str,
    level: str, keywords: str, related: str, outcomes: str,
) -> dict[str, object]:
    def split_lines(text: str) -> list[str]:
        return [line.strip() for line in (text or "").splitlines() if line.strip()]

    def split_commas(text: str) -> list[str]:
        return [item.strip() for item in (text or "").replace("\n", ",").split(",") if item.strip()]

    return {
        "answer": answer.strip(),
        "simple_explanation": simple.strip(),
        "real_world_example": real.strip(),
        "activity": activity.strip(),
        "fun_fact": fun.strip(),
        "code": code.strip(),
        "level": level,
        "keywords": split_commas(keywords),
        "intent": [],
        "related_questions": split_lines(related),
        "learning_outcomes": split_lines(outcomes),
    }


def card_editor(card: Card | None) -> None:
    """One editor for add/edit workflows, grouped by teaching purpose."""
    labels = {category_meta(name)["label"]: name for name in ENGINE.categories}
    options = [*labels.keys(), NEW_TRACK]
    current_label = category_meta(card.category)["label"] if card else options[0]
    slot = card.question if card else "new"

    st.markdown('<div class="studio-heading">1 · Identity</div>', unsafe_allow_html=True)
    left, right = st.columns([3, 1])
    with left:
        question = st.text_input("Question *", value=card.question if card else "", placeholder="What is a buzzer?", key=f"q_{slot}")
    levels = ["Beginner", "Intermediate", "Advanced"]
    level_index = levels.index(card.level) if card and card.level in levels else 0
    with right:
        level = st.selectbox("Difficulty", levels, index=level_index, key=f"lv_{slot}")

    track_label = st.selectbox("Topic track", options, index=options.index(current_label), key=f"tk_{slot}")
    track = labels.get(track_label, "")
    if track_label == NEW_TRACK:
        track = normalize_track(st.text_input("New track name", placeholder="e.g. drones", key=f"tkn_{slot}"))

    st.markdown('<div class="studio-heading">2 · Core teaching content</div>', unsafe_allow_html=True)
    answer = st.text_area("Detailed answer *", value=card.answer if card else "", height=130, key=f"a_{slot}")
    columns = st.columns(2)
    simple = columns[0].text_area("In simple words", value=card.simple_explanation if card else "", height=100, key=f"s_{slot}")
    real = columns[1].text_area("Real-world example", value=card.real_world_example if card else "", height=100, key=f"r_{slot}")
    activity = st.text_area("Hands-on lab activity", value=card.activity if card else "", height=90, key=f"ac_{slot}")

    st.markdown('<div class="studio-heading">3 · Technical support</div>', unsafe_allow_html=True)
    code = st.text_area("Arduino code (optional)", value=card.code if card else "", height=170, key=f"c_{slot}")
    keywords = st.text_input("Keywords (comma separated)", value=", ".join(card.keywords) if card else "", key=f"k_{slot}")
    fun = st.text_input("Fun fact (optional)", value=card.fun_fact if card else "", key=f"f_{slot}")

    st.markdown('<div class="studio-heading">4 · Learning outcomes & relationships</div>', unsafe_allow_html=True)
    outcomes = st.text_area("Learning outcomes (one per line)", value="\n".join(card.learning_outcomes) if card else "", height=90, key=f"o_{slot}")
    related = st.text_area("Related questions (one per line)", value="\n".join(card.related_questions) if card else "", height=90, key=f"rq_{slot}")
    st.caption("Use existing question titles for relationships. Unknown references are safely ignored during the data-quality pass.")

    save_column, delete_column = st.columns([1, 4])
    if save_column.button("💾 Save card", type="primary", key=f"save_{slot}"):
        if not question.strip() or not answer.strip():
            st.error("Question and detailed answer are required before saving.")
            return
        if not track:
            st.error("Choose an existing topic track or enter a valid new track name.")
            return
        payload = card_payload(answer, simple, real, activity, fun, code, level, keywords, related, outcomes)
        error = save_card(track, question, payload, original_question=card.question if card else "", original_category=card.category if card else "")
        if error:
            st.error(error)
        else:
            reload_engine()
            st.session_state.studio_flash = f"Saved “{question.strip()}” — it is live in the tutor now."
            st.session_state.pop("studio_selected", None)
            if card is None:
                for prefix in ("q", "a", "s", "r", "ac", "c", "k", "o", "rq", "f", "tkn"):
                    st.session_state.pop(f"{prefix}_new", None)
            st.rerun()

    if card is not None and delete_column.button("🗑️ Delete this card", key=f"del_{slot}"):
        error = delete_card(card.category, card.question)
        if error:
            st.error(error)
        else:
            reload_engine()
            st.session_state.studio_flash = f"Deleted “{card.question}”."
            st.session_state.pop("studio_selected", None)
            st.rerun()

# ------------------------------------------------------------------ teacher authentication
TEACHER_ID = "YOUR USER ID"
TEACHER_PASSWORD = "YOUR PASSWORD"


def _password_digest(password: str) -> str:
    """Return a stable PBKDF2-HMAC-SHA256 digest for the configured password."""
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        b"pssemr-teacher-auth-v1",
        200_000,
    ).hex()


TEACHER_PASSWORD_DIGEST = _password_digest(TEACHER_PASSWORD)


def _teacher_credentials_valid(teacher_id: str, password: str) -> bool:
    """Validate credentials without modifying widget-owned session-state keys."""
    if not hmac.compare_digest((teacher_id or "").strip(), TEACHER_ID):
        return False
    candidate = _password_digest(password or "")
    return hmac.compare_digest(candidate, TEACHER_PASSWORD_DIGEST)


def teacher_login() -> bool:
    """Show teacher login until authenticated; returns True when unlocked."""
    if st.session_state.get("teacher_authenticated", False):
        top_left, top_right = st.columns([5, 1])
        with top_left:
            st.success("Teacher mode unlocked · knowledge editing is enabled.")
        with top_right:
            if st.button("🔒 Sign out", key="teacher_signout", use_container_width=True):
                st.session_state.teacher_authenticated = False
                st.rerun()
        return True

    st.markdown(
        '<div class="card"><div class="lesson-heading">🔐 Teacher access</div>'
        '<p style="color:var(--muted);margin:4px 0 12px">Teacher Studio is protected. Students can use the tutor, library and quizzes, but only an authenticated teacher can modify knowledge.json.</p></div>',
        unsafe_allow_html=True,
    )

    with st.form("teacher_login_form", clear_on_submit=False):
        teacher_id = st.text_input(
            "Teacher ID",
            placeholder="Enter teacher ID",
            key="teacher_login_id_input",
        )
        password = st.text_input(
            "Password",
            type="password",
            placeholder="Enter teacher password",
            key="teacher_login_password_input",
        )
        submitted = st.form_submit_button("🔓 Unlock Teacher Studio", type="primary", use_container_width=True)

    if submitted:
        if _teacher_credentials_valid(teacher_id, password):
            st.session_state.teacher_authenticated = True
            st.rerun()
        else:
            st.error("Invalid Teacher ID or password.")

    st.caption("Teacher authentication is local to this Streamlit session.")
    return False


def page_studio() -> None:
    if not teacher_login():
        return

    section("Teacher studio", "Add or edit learning cards offline — saved straight into knowledge.json.", "Teacher tools")

    flash = st.session_state.studio_flash
    if flash:
        st.session_state.studio_flash = ""
        st.success(flash)

    st.markdown(
        '<div class="callout sky"><b>No code, no internet</b>'
        'Anything you save here is written to the same knowledge.json the tutor reads, so the new question '
        'is answerable immediately — searching, the library and the quiz all pick it up. '
        'A backup copy is kept as knowledge.json.bak on every save.</div>',
        unsafe_allow_html=True,
    )

    add_tab, edit_tab, backup_tab = st.tabs(["➕ Add a question", "✏️ Edit existing", "💾 Backup & restore"])

    with add_tab:
        card_editor(None)

    with edit_tab:
        titles = {f"{card.icon}  {card.question}  ·  {card.category_label}": card.question for card in ENGINE.cards}
        picked = st.selectbox("Pick a card to edit", ["", *titles.keys()], key="studio_selected",
                              format_func=lambda text: text or "Choose a card…")
        chosen = ENGINE.by_question.get(titles.get(picked, ""))
        if chosen is None:
            st.caption("Select a card above to edit or delete it.")
        else:
            card_editor(chosen)

    with backup_tab:
        st.markdown("**Download a backup** of the whole question bank — keep it on a pen drive before a demo.")
        st.download_button(
            "⬇️ Download knowledge.json",
            data=KNOWLEDGE_FILE.read_text(encoding="utf-8"),
            file_name="knowledge.json",
            mime="application/json",
        )
        st.markdown("**Restore or merge** a knowledge.json from another laptop. Existing cards with the same question are overwritten.")
        uploaded = st.file_uploader("Upload knowledge.json", type="json", key="studio_upload")
        if uploaded is not None and st.button("📥 Merge into the library", key="studio_merge"):
            added, error = merge_knowledge(uploaded.getvalue())
            if error:
                st.error(error)
            else:
                reload_engine()
                st.session_state.studio_flash = f"Merged {added} card(s) into the library."
                st.rerun()


def normalize_track(name: str) -> str:
    cleaned = (name or "").strip().casefold()
    return re.sub(r"[^a-z0-9]+", "_", cleaned).strip("_")


def merge_knowledge(raw: bytes) -> tuple[int, str]:
    try:
        payload = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        return 0, f"That file is not valid JSON: {error}"
    if not isinstance(payload, dict):
        return 0, "The file must contain a dictionary of tracks."

    added = 0
    for category, entries in payload.items():
        if not isinstance(entries, dict):
            continue
        for question, entry in entries.items():
            if not isinstance(entry, dict) or not str(entry.get("answer", "")).strip():
                continue
            error = save_card(str(category), str(question), entry, original_question=str(question),
                              original_category=str(category))
            if error:
                return added, error
            added += 1
    if not added:
        return 0, "No valid cards found in that file."
    return added, ""


def page_dashboard() -> None:
    section("Lab dashboard", "Live library coverage and current session activity — all derived from the local knowledge file.", "For the client")
    render_stats()

    left, right = st.columns([3, 2])
    with left:
        st.markdown("**Cards per track**")
        counts = sorted(
            ((category_meta(name)["label"], category_meta(name)["icon"], len(cards)) for name, cards in ENGINE.categories.items()),
            key=lambda row: row[2],
            reverse=True,
        )
        peak = max((row[2] for row in counts), default=1)
        rows = "".join(
            f'<div class="barrow"><span class="barlabel">{icon} {esc(label)}</span>'
            f'<span class="bartrack"><span class="barfill" style="width:{count / peak * 100:.0f}%"></span></span>'
            f'<span class="barvalue">{count}</span></div>'
            for label, icon, count in counts
        )
        st.markdown(f'<div class="card">{rows}</div>', unsafe_allow_html=True)
    with right:
        explored = len(st.session_state.seen_cards)
        coverage = int(explored / ENGINE.total_cards * 100) if ENGINE.total_cards else 0
        minutes = max(1, int((datetime.now() - st.session_state.session_start).total_seconds() // 60))
        st.markdown(
            f"""
<div class="card">
  <p style="margin:0 0 6px; font-weight:800">Session snapshot</p>
  <div class="score">{coverage}%<small>of library explored</small></div>
  <p style="margin-top:10px">🧑‍🎓 {len(st.session_state.messages) // 2} questions asked</p>
  <p>📇 {explored} cards opened</p>
  <p>⏱️ {minutes} minute(s) of learning time</p>
  <p>🔒 0 network calls — fully offline</p>
</div>
""",
            unsafe_allow_html=True,
        )

    st.markdown("**Why this works in a low-connectivity classroom**")
    columns = st.columns(3)
    highlights = [
        ("⚡", "Instant answers", "Sub-second retrieval on a laptop, no GPU, no API keys, no monthly cost."),
        ("🧭", "Teacher-designed", "Every card carries a simple explanation, a real-world link and a lab activity."),
        ("🛠️", "Grows with the lab", "Add a question in Teacher Studio and it becomes live after the save refresh."),
    ]
    for column, (icon, title, blurb) in zip(columns, highlights):
        column.markdown(
            f'<div class="tile"><div class="ico">{icon}</div><h4>{esc(title)}</h4><p>{esc(blurb)}</p></div>',
            unsafe_allow_html=True,
        )


# ------------------------------------------------------------------ sidebar
with st.sidebar:
    logo = crest_uri()
    sidebar_logo = (
        f'<img class="school-logo-sidebar" src="{logo}" alt="PSSEMR Tholahunse, Karnataka school logo">'
        if logo
        else '<div class="school-logo-fallback sidebar-fallback" role="img" aria-label="PSSEMR Tholahunse branding fallback"><strong>PSSEMR</strong><span>Tholahunse · Karnataka</span></div>'
    )
    st.markdown(
        f"""
<div class="brand">
  {sidebar_logo}
  <div class="brand-copy">
    <span>Tholahunse &nbsp;·&nbsp; Robotics Lab</span>
  </div>
</div>
""",
        unsafe_allow_html=True,
    )

    st.radio(
        "Navigate",
        ["🤖 Ask the Tutor", "🧭 Topic Explorer", "📚 Knowledge Library", "🎯 Quiz Arena", "✍️ Teacher Studio", "📊 Lab Dashboard"],
        key="nav",
        label_visibility="collapsed",
    )

    st.markdown("---")
    st.toggle("🌗 Dark mode", key="dark_mode")

    if st.session_state.messages:
        st.download_button(
            "⬇️ Export session notes",
            data=transcript_text(),
            file_name=f"stem_mentor_notes_{datetime.now():%Y%m%d_%H%M}.txt",
            mime="text/plain",
        )
        if st.button("🧹 Clear chat"):
            st.session_state.messages = []
            st.rerun()

    st.markdown(
        f"""
<div class="side-note">
  <span class="live-dot"></span><b>Offline mode active</b><br>
  {ENGINE.total_cards} learning cards · {ENGINE.total_categories} tracks<br>
  Source: <code>knowledge.json</code>
</div>
""",
        unsafe_allow_html=True,
    )
    st.caption("Tip: add new questions from ✍️ Teacher Studio — no code, no internet.")


# ------------------------------------------------------------------ run
if LOAD_ERROR:
    st.error(LOAD_ERROR)
    st.stop()

pending = st.session_state.pending_question
if pending:
    st.session_state.pending_question = None
    push_exchange(pending)

PAGES = {
    "🤖 Ask the Tutor": page_tutor,
    "🧭 Topic Explorer": page_explorer,
    "📚 Knowledge Library": page_library,
    "🎯 Quiz Arena": page_quiz,
    "✍️ Teacher Studio": page_studio,
    "📊 Lab Dashboard": page_dashboard,
}
render_masthead()
PAGES[st.session_state.nav]()

st.markdown(
    f"""
<div class="footer">
  Built for <b>{esc(SCHOOL)}</b> · {esc(LAB)} · Offline Robotics &amp; STEM Mentor
  &nbsp;•&nbsp; {ENGINE.total_cards} cards &nbsp;•&nbsp; v2.0
</div>
""",
    unsafe_allow_html=True,
)
