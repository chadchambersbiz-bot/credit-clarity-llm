# Credit Clarity LLM

An applied LLM system that generates structured, explainable credit decision summaries using Retrieval-Augmented Generation (RAG), validation guardrails, and evaluation logging.

This project demonstrates how large language models can be safely integrated into high-trust, decision-support systems with attention to latency, structure, and explainability.

---

## 1. Problem

Credit decisions are often perceived as opaque. Applicants may receive an approval or denial without understanding the reasoning behind the decision.

This application demonstrates how LLMs can:

- Translate structured underwriting data into plain-English explanations
- Reference supporting policy rules
- Enforce structured outputs
- Apply validation guardrails
- Measure latency and reliability

The goal is to explore how generative AI can enhance transparency while maintaining reliability and auditability in regulated contexts.

---

## 2. LLM(s) Used and Why

### Models

- `gpt-4o-mini` (chat completion model)
- `text-embedding-3-small` (embedding model)

### Why These Models

- Strong structured reasoning capabilities
- Reliable JSON-style outputs
- Lower hallucination rate when temperature is constrained
- Deterministic behavior at low temperature settings

Temperature is configured to **0.1** to reduce variability and improve output consistency.

---

## 3. Architecture Overview

### High-Level Flow

User Input → Retrieval → Prompt Construction → LLM Inference → Validation → Response

### Components

- **FastAPI backend**
- **RAG retrieval layer**
- **FAISS vector index**
- **LLM inference service**
- **Schema validation layer**
- **Latency evaluation wrapper**

---

## 4. Retrieval-Augmented Generation (RAG)

Underwriting policies are embedded and indexed using FAISS.

### Process

1. Policy documents are embedded using OpenAI embeddings.
2. User input is embedded at runtime.
3. Top-K most similar policies are retrieved.
4. Retrieved policies are injected into the LLM prompt.
5. The model is instructed to use only the provided policy context.

Hybrid retrieval can be extended with metadata filtering (e.g., approval vs denial scenarios).

---

## 5. Prompting Strategy

Prompts are structured to reduce hallucination and enforce consistency:

- Clear system role definition
- Strict output schema requirements
- Retrieved policy context injection
- Explicit constraints:
  - Use ONLY provided policies
  - Do not invent new rules
  - Return valid JSON only

### Expected Output Schema

```json
{
  "explanation": "Plain-English explanation of the decision",
  "referenced_policies": ["POLICY_1", "POLICY_3"],
  "confidence_score": 0.87
}
```

## 6) Validation & Guardrails

To reduce non-deterministic risk, the system includes multiple validation layers after LLM inference:

- JSON parsing validation
- Required key enforcement (`explanation`, `referenced_policies`, `confidence_score`)
- Type validation for `referenced_policies` (must be a list)
- Confidence score structure enforcement (numeric, 0–1 range)
- Fallback response if validation fails

These guardrails help mitigate:

- Hallucinated references
- Format drift
- Missing required explanation fields
- Invalid or partial model outputs

The system is intentionally defensive: model output is treated as untrusted until validated.

---

## 7) Evaluation & Iteration

An evaluation wrapper tracks:

- Response latency
- Validation success rate
- Retrieval Top-K impact on output quality
- Iterative prompt refinements

Prompt iterations focused on:

- Reducing unsupported claims
- Improving citation accuracy
- Increasing structural reliability
- Reducing verbosity while preserving clarity

This project emphasizes measurable iteration rather than prompt experimentation alone.

---

## 8) Tradeoffs & Limitations

- Confidence score is model-generated (heuristic, not calibrated)
- Retrieval quality depends on embedding precision
- Policy dataset is intentionally simplified for demonstration
- No human-in-the-loop review mechanism yet
- Not a replacement for formal regulatory compliance systems

Future improvements could include:

- Enforced structured JSON mode
- Retry-with-repair logic for schema correction
- Human feedback loop integration
- Drift detection over time
- Multi-model validation strategies

---

## 9) How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Set environment variable

On macOS / Linux:

```bash
export OPENAI_API_KEY="your_key_here"
```

On Windows (PowerShell):

setx OPENAI_API_KEY "your_key_here"
