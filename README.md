# 🏥 GenAI Client Intelligence

A simple AI-powered prototype that analyzes client-coach conversations and generates structured client intelligence reports using a Large Language Model (LLM).

## 📌 Project Overview

Health coaches often spend significant time reviewing long conversations to understand a client's progress.

This prototype automates that process by analyzing conversation transcripts and generating actionable insights such as:

- Weekly Client Summary
- Nutrition Adherence
- Exercise / Steps
- Sleep Analysis
- Water Intake
- Symptoms / Stress
- Engagement Level
- Key Barriers
- Pending Actions
- Risk / Attention Flags
- Coach Recommendations
- Supporting Evidence
- Human Review (Approve / Edit / Reject)

The system also distinguishes between:

- ✅ Confirmed Facts
- 👤 Client Reported Information
- 🤖 AI Inference
- ❓ Missing Information

---

## 🛠 Tech Stack

- Python
- Streamlit
- OpenAI API (or Gemini API)
- Python Dotenv

---

## 📂 Project Structure

```
genai-client-intelligence/
│
├── app.py
├── llm.py
├── parser.py
├── prompt.py
├── requirements.txt
├── README.md
├── .env
│
└── uploads/
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/Palash##8888/genai-client-intelligence.git

cd genai-client-intelligence
```

---

### 2. Create Virtual Environment (Optional)

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Mac/Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure API Key

Create a `.env` file in the project root.

```
OPENAI_API_KEY=your_api_key_here
```

---

### 5. Run the Application

```bash
streamlit run app.py
```

---

## 📋 How to Use

1. Launch the application.
2. Upload a client-coach conversation (.txt).
3. Click **Analyze Conversation**.
4. Review the generated client intelligence report.
5. Use the **Approve**, **Edit**, or **Reject** buttons for human review.

---

## 📊 Example Output

The application generates:

- Weekly Summary
- Nutrition Adherence
- Exercise Analysis
- Sleep Analysis
- Water Intake
- Stress & Symptoms
- Engagement Level
- Key Barriers
- Pending Actions
- Risk Flags
- Coach Recommendation
- Supporting Evidence

---

## 🔄 Workflow

```
Conversation
      │
      ▼
Upload File
      │
      ▼
Parse Conversation
      │
      ▼
LLM Analysis
      │
      ▼
Generate Client Intelligence
      │
      ▼
Display Dashboard
      │
      ▼
Approve / Edit / Reject
```

---

## 📌 Features

- AI-powered conversation analysis
- Structured health insights
- Evidence-backed findings
- Human review workflow
- Easy-to-use Streamlit interface
- Modular Python architecture

---

## 📄 License

This project is developed as a prototype for the **GenAI Client Intelligence Mini-Case Assignment**.

---
