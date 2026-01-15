# 🍽️ DietraAI — Intelligent Meal & Budget-Aware Nutrition Assistant

DietraAI is an academic AI project that helps users decide **what to cook** based on:
- Available ingredients (pantry)
- Nutrition goals (protein, calories)
- Budget constraints
- Explainable AI reasoning (GraphRAG)

The project combines **NoSQL databases**, **knowledge graphs**, and **LLM-based reasoning** to solve a real daily-life problem.

---

## 🎯 Problem Statement

Many people struggle daily with questions such as:
- *What can I cook with what I already have?*
- *How can I eat high-protein meals on a small budget?*
- *What meals fit my dietary constraints?*

These decisions are often time-consuming and poorly optimized.

---

## 💡 Solution — What DietraAI Does

DietraAI:
- Stores ingredients, recipes, and pantry data in a **NoSQL database (MongoDB)**
- Builds a **knowledge graph** connecting recipes, ingredients, nutrients, and user goals
- Uses **GraphRAG** to retrieve relevant graph context
- Uses an **LLM** to generate human-readable explanations

Example:
> “Why is this recipe good for me given my budget and nutrition goal?”

---

## 🧠 Why GraphRAG?

Unlike a simple chatbot, DietraAI:
- Reasons over **structured data**
- Explains *why* a recipe is suggested
- Combines graph traversal + retrieval + generation

This improves:
- Transparency
- Reliability
- Academic relevance

---

## 🏗️ Architecture Overview

Frontend (HTML/CSS/JS)
↓
FastAPI Backend
↓
MongoDB (NoSQL)
↓
Knowledge Graph (Recipes ↔ Ingredients ↔ Nutrients)
↓
GraphRAG + LLM (Gemini)


---

## 🗂️ Project Structure

dietraai/
│
├── backend/
│ ├── main.py # FastAPI entry point
│ ├── routes/ # API endpoints
│ ├── services/ # Business logic & AI reasoning
│ ├── models/ # Data models
│
├── frontend/
│ ├── index.html
│ ├── style.css
│ ├── app.js
│
└── README.md

---

## 🔌 Main API Endpoints

| Method | Endpoint        | Description |
|------|-----------------|-------------|
| GET  | `/`             | Health check |
| POST | `/ingredients`  | Add ingredient |
| POST | `/recipes`      | Add recipe |
| POST | `/pantry`       | Update pantry |
| POST | `/rag/ask`      | Ask DietraAI a question |

---

## 🧪 Example Questions (Demo Ready)

- *High protein meals under 50 MAD*
- *What can I cook right now?*
- *Cheap vegan meals*
- *Meals with low carbs*
- *Why is this recipe good for me?*

---

## ▶️ How to Run the Project Locally

### Backend
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 -m uvicorn main:app --reload


Backend runs at:
http://127.0.0.1:8000


Frontend :

Open:
frontend/index.html
in your browser.

⚠️ Limitations

Small demo dataset
Manual data input
Basic natural language parsing

🚀 Future Improvements

User profiles
Automatic shopping list generation
Meal planning for multiple days
Mobile application
Add Derija Language
Graph visualization UI

