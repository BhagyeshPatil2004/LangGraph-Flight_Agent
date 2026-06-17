# ✈️ AI Travel Booking System (LangGraph Multi-Agent)

A sophisticated multi-agent AI travel planning system built with **LangGraph**, **Streamlit**, and **Groq (LLaMA 3.3 70B)**. This application orchestrates multiple specialized AI agents to search for flights, find hotels, and generate comprehensive day-by-day travel itineraries.

## ✨ Features

- **Multi-Agent Architecture**: Uses LangGraph to manage state and coordinate four distinct agents:
  1. `Flight Agent`: Searches for relevant flights.
  2. `Hotel Agent`: Uses Tavily Search to find top-rated hotels.
  3. `Itinerary Agent`: Compiles the data into a structured itinerary.
  4. `Final Agent`: Reviews and formats the final travel plan.
- **Beautiful UI**: A premium, responsive Dark Mode UI built with Streamlit and custom CSS.
- **State Persistence**: Uses **PostgreSQL** to save agent memory and chat history across sessions.
- **PDF Export**: One-click download of your generated travel plan as a formatted PDF.

## 🛠️ Tech Stack

- **Framework**: [LangGraph](https://python.langchain.com/docs/langgraph) & [LangChain](https://python.langchain.com/)
- **UI**: [Streamlit](https://streamlit.io/)
- **LLM**: Groq API (LLaMA 3.3 70B)
- **Web Search**: Tavily Search API
- **Database**: PostgreSQL (via `psycopg` pool)
- **PDF Generation**: `fpdf2`

---

## 🚀 Setup & Installation

### 1. Prerequisites
- Python 3.10+
- PostgreSQL server running locally (or remotely)

### 2. Clone the Repository
```bash
git clone https://github.com/BhagyeshPatil2004/LangGraph-Flight_Agent.git
cd LangGraph-Flight_Agent
```

### 3. Set Up Virtual Environment
```bash
python3 -m venv langgraph_env
source langgraph_env/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
pip install fpdf2
```

### 5. Environment Variables
Create a `.env` file in the root directory and add your API keys:
```env
# API Keys
GROQ_API_KEY="your_groq_api_key"
TAVILY_API_KEY="your_tavily_api_key"
AVIATIONSTACK_API_KEY="your_aviationstack_api_key"

# PostgreSQL Database URL
DATABASE_URL="postgresql://postgres:postgres@localhost:5432/langgraph_memory"
```
*(Make sure to create a database named `langgraph_memory` in your PostgreSQL instance before running).*

### 6. Run the Application
```bash
streamlit run streamlit_app.py
```
Your app will be available at `http://localhost:8501`.

---

## 🔒 Security Note
The `.env` file containing your API keys is intentionally excluded from version control via `.gitignore`. **Never commit your API keys to GitHub.**

## 🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/BhagyeshPatil2004/LangGraph-Flight_Agent/issues).
