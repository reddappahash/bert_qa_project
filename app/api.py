from fastapi import APIRouter
from app.schemas import QaRequest, QaResponse
from app.service import BertQaService

router = APIRouter()
qa_service = BertQaService()

@router.post("/qa", response_model=QaResponse)
def question_answer(request: QaRequest):
    answer, confidence = qa_service.answer(
        request.question,
        request.context
    )
    return QaResponse(answer=answer, confidence=confidence)
