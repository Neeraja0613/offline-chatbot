# Introduction
This project evaluates the feasibility of using a locally hosted Large Language Model (Llama 3.2 via Ollama) for customer support in an e-commerce setting. It also compares the effectiveness of Zero-shot and One-shot prompting techniques.

# Methodology
A total of 20 customer queries were adapted to an e-commerce context. Each query was processed using two prompting strategies:

- Zero-shot prompting (no example provided)
- One-shot prompting (one example included)

Responses were evaluated using three criteria:
- Relevance (1–5)
- Coherence (1–5)
- Helpfulness (1–5)

# Results & Analysis

### Average Scores

Zero-shot:
- Relevance: 4.85
- Coherence: 5.0
- Helpfulness: 4.35

One-shot:
- Relevance: 4.65
- Coherence: 5.0
- Helpfulness: 4.25

### Observations

- Both methods produced highly coherent responses (perfect score of 5.0).
- Zero-shot prompting slightly outperformed one-shot in relevance and helpfulness.
- One-shot prompting provided more structured and consistent tone in some cases.
- However, in certain queries, one-shot responses introduced incorrect assumptions (e.g., account requirement, cancellation policies).

### Examples

- Query 10 (exchange size): One-shot performed better by giving a clear solution.
- Query 13 (guest checkout): One-shot gave incorrect information, reducing relevance.
- Query 5 (delivery time): Zero-shot provided more actionable guidance.

# Conclusion & Limitations

The Llama 3.2 3B model is effective for basic customer support tasks when deployed locally. It produces highly coherent and relevant responses.

However, limitations include:
- No real-time data access (order tracking, inventory)
- Occasional hallucinations or incorrect assumptions
- Slight inconsistency in responses across prompting styles

Overall, the model is suitable for offline, privacy-focused customer support systems, but requires integration with real backend data for production use.

# Future Improvements

- Integrate with a database (RAG)
- Use larger models for better accuracy
- Add conversation memory
- Build a user interface for real-world use