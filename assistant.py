from fastapi import APIRouter

router = APIRouter(prefix="/assistant")

@router.post("/")
def ask(question: str):
    return {
        "question": question,
        "response": "IBM Bob analyzed the engineering context."
    }
