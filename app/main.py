from fastapi import FastAPI
from pydantic import BaseModel
from app.retrieval import PolicyRetriever
from app.llm_service import generate_explanation
from app.validation import validate_output
from app.evaluation import measure_latency

app = FastAPI()
retriever = PolicyRetriever()

class DecisionInput(BaseModel):
    decision: str
    risk_factors: dict

@app.post("/explain")
def explain_decision(input_data: DecisionInput):
    query = f"{input_data.decision} {input_data.risk_factors}"

    policies = retriever.retrieve(query)

    raw_output, latency = measure_latency(
        generate_explanation,
        input_data.dict(),
        policies
    )

    is_valid, result = validate_output(raw_output)

    return {
        "valid": is_valid,
        "latency_seconds": latency,
        "result": result
    }