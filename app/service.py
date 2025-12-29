import torch
from transformers import (
    AutoTokenizer,
    AutoModelForQuestionAnswering
)
from app.config import MODEL_NAME, DEVICE

class BertQaService:

    def __init__(self):
        self.tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
        self.model = AutoModelForQuestionAnswering.from_pretrained(MODEL_NAME)
        self.model.to(DEVICE)
        self.model.eval()

    def answer(self, question: str, context: str):

        inputs = self.tokenizer(
            question,
            context,
            return_tensors="pt",
            truncation=True,
            max_length=384
        ).to(DEVICE)

        with torch.no_grad():
            outputs = self.model(**inputs)

        start_logits = outputs.start_logits
        end_logits = outputs.end_logits

        start_index = torch.argmax(start_logits)
        end_index = torch.argmax(end_logits)

        answer_tokens = inputs["input_ids"][0][start_index:end_index + 1]
        answer = self.tokenizer.decode(answer_tokens, skip_special_tokens=True)

        confidence = (
            torch.softmax(start_logits, dim=-1)[0][start_index].item() *
            torch.softmax(end_logits, dim=-1)[0][end_index].item()
        )

        return answer, confidence
