# Ai-Agent-for-Doctor-appointment
# 🏥 Intelligent Doctor Appointment Agent with LangGraph & Llama 3

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![LangGraph](https://img.shields.io/badge/LangGraph-Stateful_Agents-orange)](https://langchain-ai.github.io/langgraph/)
[![Streamlit](https://img.shields.io/badge/Streamlit-UI-red)](https://streamlit.io/)
[![Llama 3](https://img.shields.io/badge/Model-Llama_3_(Groq)-purple)](https://groq.com/)

An AI-powered booking system that automates patient intake, negotiates appointment slots, and manages doctor schedules using a state-aware conversational agent. 

Built with **LangGraph** for orchestration and **Pandas** for algorithmic conflict resolution, wrapped in a modern **Streamlit** interface.

---

## 🚀 Key Features

* **🧠 Conversational AI:** Uses **Llama 3 (via Groq)** to understand natural language queries, extracting Name, Date, and Time without rigid keyword matching.
* **🛡️ Conflict Resolution Engine:** Algorithmic validation using **Pandas** to check real-time doctor availability and prevent double-booking.
* **💡 Smart Recommendations:** If a slot is taken, the agent intelligently ranks and suggests the next available slots to the user.
* **💾 Structured Persistence:** Converts unstructured chat logs into validated CSV records (`patient_bookings.csv`).
* **📊 Admin Dashboard:** Integrated side-panel to view, filter, and download booking data in real-time.

---

## 🛠️ Tech Stack

* **LLM Orchestration:** LangGraph, LangChain
* **Model:** Llama 3.1-8b-instant (Groq API)
* **Backend Logic:** Python, Pandas (Data Manipulation), Regex
* **Frontend:** Streamlit (Chat UI + Admin Panel)
* **Data Storage:** CSV (Flat-file database)

---

## 📂 Project Structure

```bash
├── appointment_agent.py    # Core LangGraph Agent logic (State Graph, Tools, LLM)
├── streamlit_app.py        # Frontend UI (Chat Interface & Admin Sidebar)
├── doctor_availability.csv # Source data for doctor's schedule
├── patient_bookings.csv    # (Auto-generated) Database of confirmed bookings
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
