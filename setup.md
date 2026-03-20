# Setup Instructions

## 1. Install Prerequisites

### Install Python
Make sure Python (version 3.8 or above) is installed.

Check installation:
```

python --version

```

---

### Install Ollama
Download and install Ollama from the official website.

After installation, verify:
```

ollama --version

```

---

## 2. Download the Model

Pull the Llama 3.2 model using:
```

ollama pull llama3.2:3b

```

---

## 3. Set Up Project Environment

Navigate to the project directory:
```

cd ecommerce-chatbot

```

Create a virtual environment:
```

python -m venv venv

```

Activate the virtual environment:

- On Windows:
```

venv\Scripts\activate

```

---

## 4. Install Dependencies

Install required Python libraries:
```

pip install requests datasets

```

---

## 5. Run the Ollama Server

Ensure Ollama is running in the background.  
It will automatically start when you run a model.

(Optional test):
```

ollama run llama3.2:3b

```

Exit using:
```

/bye

```

---

## 6. Run the Chatbot

Execute the chatbot script:
```

python chatbot.py

```

---

## 7. View Results

After execution, results will be saved in:
```

eval/results.md

```

Open this file to:
- View responses
- Add evaluation scores (Relevance, Coherence, Helpfulness)

---

## 8. Notes

- Ensure the Ollama server is running at:
```

[http://localhost:11434](http://localhost:11434)

```

- If you face connection errors:
  - Restart Ollama
  - Check internet (for first-time model download)
  - Ensure correct model name: `llama3.2:3b`

---

## 9. Project Structure

```

ecommerce-chatbot/
│
├── chatbot.py
├── README.md
├── setup.md
├── report.md
│
├── prompts/
│   ├── zero_shot_template.txt
│   └── one_shot_template.txt
│
└── eval/
└── results.md

```

---

## 10. Completion

Once completed:
- Fill evaluation scores in `results.md`
- Review `report.md`
- Upload project to GitHub

---
```