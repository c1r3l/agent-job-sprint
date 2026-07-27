"""FastAPI application entrypoint."""

from fastapi import FastAPI

from app.config import get_settings
from app.schemas import (
    AnswerItem,
    HealthResponse,
    QuestionRequest,
    QuestionResponse,
    QuestionStatus,
)

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Accepts user questions and returns structured results.",
)


@app.get("/health", response_model=HealthResponse, tags=["system"])
def health() -> HealthResponse:
    """Return service health information."""
    return HealthResponse(
        status="ok",
        app_name=settings.app_name,
        version=settings.app_version,
    )


@app.post("/questions", response_model=QuestionResponse, tags=["questions"])
def ask_question(payload: QuestionRequest) -> QuestionResponse:
    """Receive a user question and return a structured result.

    This endpoint currently returns a deterministic placeholder answer so the
    API contract is ready for later agent / LLM integration.
    """
    question = payload.question.strip()
    summary = f"Received question: {question}"

    answers = [
        AnswerItem(
            key="echo",
            value=question,
            confidence=1.0,
        ),
        AnswerItem(
            key="intent",
            value="general_question",
            confidence=0.5,
        ),
    ]

    if payload.context:
        answers.append(
            AnswerItem(
                key="context_keys",
                value=sorted(payload.context.keys()),
                confidence=1.0,
            )
        )

    return QuestionResponse(
        status=QuestionStatus.SUCCESS,
        question=question,
        summary=summary,
        answers=answers,
        metadata=payload.metadata,
    )
