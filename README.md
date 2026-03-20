# 🛍️ Offline Customer Support Chatbot (LLM-Based)

## 📌 Overview
This project implements a **fully offline customer support chatbot** for an e-commerce platform using a locally deployed Large Language Model (LLM). The chatbot is built using **Ollama** and **Llama 3.2 (3B)**, ensuring complete data privacy with no external API usage.

The system processes customer queries and generates responses using two prompt engineering techniques:
- **Zero-shot prompting**
- **One-shot prompting**

The project also includes a structured evaluation to compare the effectiveness of both methods.

---

## 🎯 Objectives
- Build a **local AI chatbot** for customer support
- Learn **LLM deployment using Ollama**
- Apply **prompt engineering techniques**
- Evaluate model performance using a scoring system
- Ensure **data privacy** by avoiding cloud APIs

---

## 🧠 Technologies Used
- Python
- Ollama (local LLM runtime)
- Llama 3.2 (3B model)
- Requests library
- Ubuntu Dialogue Corpus (adapted queries)

---

## 🏗️ Project Structure

```

ecommerce-chatbot/
│
├── chatbot.py              # Main script to interact with LLM
├── README.md               # Project documentation
├── setup.md                # Setup instructions
├── report.md               # Final analysis report
│
├── prompts/
│   ├── zero_shot_template.txt
│   └── one_shot_template.txt
│
└── eval/
└── results.md          # Evaluation results and scores

```

---

## ⚙️ How It Works

1. Customer queries are defined in `chatbot.py`
2. Each query is inserted into:
   - Zero-shot prompt template
   - One-shot prompt template
3. Requests are sent to the local Ollama API:
```

[http://localhost:11434/api/generate](http://localhost:11434/api/generate)

```
4. Llama 3.2 generates responses
5. Results are stored in `eval/results.md`
6. Responses are manually evaluated based on:
- Relevance
- Coherence
- Helpfulness

---

## 🧪 Evaluation Criteria

Each response is scored on a scale of 1–5:

| Metric       | Description |
|-------------|------------|
| Relevance   | How well the response answers the query |
| Coherence   | Clarity and grammatical correctness |
| Helpfulness | Usefulness and actionability |

---

## 📊 Key Findings

- Both prompting methods produced **highly coherent responses**
- **Zero-shot prompting slightly outperformed one-shot** in this project
- One-shot responses were more structured but sometimes made incorrect assumptions
- The model performed well for **basic customer support tasks**

---

## ⚠️ Limitations

- No access to real-time data (orders, inventory)
- Possible hallucinations (incorrect assumptions)
- Slower response time on CPU
- Limited reasoning capability compared to larger models

---

## 🚀 Future Improvements

- Integrate with a database using **RAG (Retrieval-Augmented Generation)**
- Build a UI using Streamlit or React
- Add chat memory for multi-turn conversations
- Use larger or fine-tuned models
- Connect to real backend APIs

---

## 🔐 Why Offline LLM?

This project demonstrates:
- **Data privacy** (no external API calls)
- **Cost efficiency** (no API usage fees)
- **Full control** over model behavior

---

## ▶️ How to Run

Refer to `setup.md` for complete setup instructions.

Quick steps:
```

ollama pull llama3.2:3b
pip install requests datasets
python chatbot.py

```

---

## 👩‍💻 Author
Neeraja Palla