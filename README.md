# PSSEMR Offline Robotics & STEM Mentor

> A school-focused, offline intelligent learning assistant for robotics and STEM education.

PSSEMR is a lightweight educational application built for the **PSSEMR Tholahunse Design & Technology Lab for Robotics, Karnataka**. It provides local question retrieval, structured mini-lessons, quizzes, learning analytics, and teacher-controlled knowledge authoring without requiring an LLM API, cloud database, or internet connection.

## Why this project?

Many school robotics environments operate with limited or unreliable connectivity. PSSEMR was designed around a simple engineering principle:

**Keep the intelligence local, deterministic, explainable, and easy for teachers to maintain.**

The application reads its educational content from `knowledge.json`, retrieves the most relevant card using local matching, and presents the result as a structured learning experience.

## Key capabilities

- Offline intelligent question retrieval
- Question normalization and synonym expansion
- Fuzzy matching with RapidFuzz
- Keyword coverage and intent matching
- Confidence-based exact / match / unsure / unknown responses
- Structured learning cards with concept, simple explanation, real-world context, lab activity, code, outcomes, and related questions
- Topic Explorer generated from the live knowledge base
- Knowledge Library with search and filtering
- Quiz Arena using the same educational content layer
- Teacher Studio protected by teacher authentication
- Local knowledge editing with automatic `knowledge.json.bak` backup
- Transcript export
- Dynamic dashboard statistics
- Responsive light and dark themes
- School-branded interface with animated robotics character
- Zero external runtime services

## Architecture

```text
Student / Teacher
       │
       ▼
   Streamlit UI
       │
       ▼
    TutorEngine
       │
       ├── Text normalization
       ├── Synonym expansion
       ├── Fuzzy similarity
       ├── Keyword coverage
       ├── Intent matching
       └── Confidence scoring
       │
       ▼
  knowledge.json
       │
       ▼
Structured Learning Card
       │
       ├── Core concept
       ├── Simple explanation
       ├── Real-world connection
       ├── Lab activity
       ├── Arduino code
       ├── Learning outcomes
       └── Related questions
```

## Project structure

```text
PSSEMR-Offline-Robotics-STEM-Mentor/
├── app.py
├── theme.py
├── tutor_engine.py
├── knowledge.json
├── knowledge.json.bak
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── assets/
│   └── pssemr_crest.png
├── screenshots/
│   ├── home-light.png
│   ├── home-dark.png
│   ├── tutor-answer.png
│   ├── teacher-studio.png
│   └── quiz.png
└── docs/
    └── PSSEMR_UI_KNOWLEDGE_UPGRADE_REPORT.md
```

## Technology stack

| Layer | Technology |
|---|---|
| Language | Python |
| Application UI | Streamlit |
| Retrieval | RapidFuzz + local scoring |
| Knowledge store | JSON |
| Styling | HTML + CSS |
| Runtime | Local / offline |

The runtime dependency footprint is intentionally small:

```text
streamlit
rapidfuzz
```

## Offline by design

PSSEMR does **not** require:

- LLM APIs
- OpenAI / Gemini / Anthropic APIs
- Cloud databases
- Vector databases
- Remote inference
- External web services
- CDN-hosted assets

The current engine is a local fuzzy + keyword retrieval system over `knowledge.json`.

## Teacher Studio

Teacher Studio is the controlled authoring layer for the educational content.

```text
Teacher login
      ↓
Teacher Studio
      ↓
Add / edit / delete knowledge
      ↓
knowledge.json
      ↓
Automatic backup
      ↓
Tutor reload
```

Normal students can use the learning experience without being given access to the knowledge-authoring interface.

**Security note:** credentials must be configured privately for real deployment. Never commit a real production password to a public repository.

## Knowledge layer

The knowledge base is treated as the educational content layer rather than a simple database. Cards are designed to answer:

```text
What is it?
    ↓
Explain it simply
    ↓
Where is it used?
    ↓
Can I try it?
    ↓
Can I code it?
    ↓
What did I learn?
    ↓
What should I learn next?
```

The application derives card/category/activity/code statistics dynamically from the live knowledge file rather than hardcoding project totals.

## Screenshots

### Home — Light mode

![PSSEMR Home Light](screenshots/home-light.png)

### Home — Dark mode

![PSSEMR Home Dark](screenshots/home-dark.png)

### Tutor answer

![Tutor answer](screenshots/tutor-answer.png)

### Teacher Studio

![Teacher Studio](screenshots/teacher-studio.png)

### Quiz Arena

![Quiz Arena](screenshots/quiz.png)

## Run locally

### 1. Clone the repository

```bash
git clone https://github.com/VenkateswarluReddy24/PSSEMR-Offline-Robotics-STEM-Mentor.git
cd PSSEMR-Offline-Robotics-STEM-Mentor
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Start the application

```bash
streamlit run app.py
```

The application runs locally in your browser.

## Validation

The project has been checked for:

- Python syntax / compilation
- JSON parsing
- Light theme CSS generation
- Dark theme CSS generation
- Offline architecture
- Knowledge-card schema handling
- Related-question integrity
- Responsive UI rules

The UI/knowledge upgrade report is available in `docs/PSSEMR_UI_KNOWLEDGE_UPGRADE_REPORT.md`.

## Engineering decisions

### Why JSON?

A JSON knowledge layer keeps the project portable, transparent, easy to back up, and suitable for a school environment without requiring a database server.

### Why fuzzy matching?

Students rarely phrase the same question identically. Fuzzy matching helps bridge natural variations while keeping retrieval local and deterministic.

### Why synonym expansion?

Robotics learners may use terms such as `distance`, `HC-SR04`, and `sonar` for the same concept. Local synonym expansion improves retrieval coverage without requiring embeddings or a remote model.

### Why no LLM?

The design goal is reliable offline operation. A deterministic local engine is easier to run on a normal school laptop and easier for teachers to understand and maintain.

### Why Teacher Studio?

The educational content should be maintainable by teachers without editing Python source code. Teacher Studio separates content authoring from normal student use.

## Known scope

PSSEMR is intentionally a lightweight offline educational system. It is not designed as a general-purpose conversational LLM or internet-connected RAG platform.

## Roadmap

The repository is part of a broader AI and robotics engineering portfolio. Future work may explore separate projects in computer vision, RAG/LLM systems, AI robotics, agentic workflows, and production AI deployment.

## License

Released under the MIT License. See [`LICENSE`](LICENSE).

## Author

**Venkateswarlu Reddy**

Electronics Engineer focused on **AI, Computer Vision, Embedded Systems, and Robotics**.
