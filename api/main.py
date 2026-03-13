from fastapi import FastAPI
from pydantic import BaseModel
from agents.support_agent import agent_executor

app = FastAPI()

class Query(BaseModel):
    question: str

@app.post("/chat")
def chat(query: Query):
    response = agent_executor.invoke(
        {"input": query.question}
    )

    return {"response": response["output"]}