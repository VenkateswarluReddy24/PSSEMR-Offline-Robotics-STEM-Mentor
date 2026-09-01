# PSSEMR Offline Robotics & STEM Mentor

> Offline intelligent learning assistant for robotics and STEM education.

## 🎯 Problem

Schools often need a robotics mentor that can work without
internet connectivity or cloud AI services.

## 💡 Solution

PSSEMR provides a fully offline educational assistant using
local knowledge retrieval and structured learning cards.

## ✨ Features

- Offline intelligent question retrieval
- Fuzzy matching
- Keyword matching
- Intent matching
- Structured learning cards
- Related-question discovery
- Quiz engine
- Teacher-only knowledge authoring
- Knowledge backup
- Learning analytics
- Light/Dark UI
- Responsive Streamlit interface
- Animated robotics interface

## 🏗️ Architecture

User
 ↓
Streamlit UI
 ↓
TutorEngine
 ↓
Question normalization
 ↓
Synonym expansion
 ↓
Fuzzy matching
 ↓
Keyword / intent scoring
 ↓
Knowledge card
 ↓
Structured lesson response

## 🛠️ Technology

Python
Streamlit
RapidFuzz
JSON
HTML/CSS

## 🔒 Offline Architecture

No LLM API
No cloud database
No external API
No remote inference
No internet required

## 👨‍🏫 Teacher Studio

Teacher authentication protects the knowledge-authoring
interface from normal student users.

## ▶️ Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
