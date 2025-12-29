from pydantic import BaseModel

class QaRequest(BaseModel):
    context: str
    question: str

class QaResponse(BaseModel):
    answer: str
    confidence: float
