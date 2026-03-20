import requests
import json

OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"


def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload)
        response.raise_for_status()
        return json.loads(response.text).get("response", "").strip()
    except requests.exceptions.RequestException as e:
        print("Error:", e)
        return "Error: Could not get response"


def load_template(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def main():

    zero_template = load_template("prompts/zero_shot_template.txt")
    one_template = load_template("prompts/one_shot_template.txt")

    queries = [
        "How do I track my order?",
        "My discount code isn't working.",
        "How can I cancel my order?",
        "Do you offer international shipping?",
        "When will my order arrive?",
        "Can I change my delivery address?",
        "I received a damaged product.",
        "How do I return an item?",
        "Where can I see my order history?",
        "Can I exchange a product for a different size?",
        "My payment failed but money was deducted.",
        "How do I apply a coupon code?",
        "Can I place an order without creating an account?",
        "Do you restock sold-out items?",
        "How long does shipping take?",
        "How do I update my account information?",
        "What payment methods do you accept?",
        "My package says delivered but I didn't receive it.",
        "Can I combine multiple orders into one shipment?",
        "How do I contact customer support?"
    ]

    with open("eval/results.md", "w", encoding="utf-8") as f:

        f.write("| Query # | Customer Query | Prompting Method | Response | Relevance | Coherence | Helpfulness |\n")
        f.write("|--------|----------------|------------------|----------|-----------|-----------|-------------|\n")

        for i, query in enumerate(queries, start=1):

            zero_prompt = zero_template.replace("{query}", query)
            zero_response = query_ollama(zero_prompt)

            one_prompt = one_template.replace("{query}", query)
            one_response = query_ollama(one_prompt)

            f.write(f"| {i} | {query} | Zero-Shot | {zero_response} |  |  |  |\n")
            f.write(f"| {i} | {query} | One-Shot | {one_response} |  |  |  |\n")

            print(f"Processed query {i}")


if __name__ == "__main__":
    main()