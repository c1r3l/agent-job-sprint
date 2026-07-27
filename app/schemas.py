"""Request and response schemas for the question API."""

from datetime import datetime, timezone
from enum import Enum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field


class QuestionStatus(str, Enum):
    """Processing status of a question."""

    SUCCESS = "success"
    PARTIAL = "partial"
    FAILED = "failed"


class QuestionRequest(BaseModel):
    """Incoming user question payload."""

    question: str = Field(
        ...,
        min_length=1,
        max_length=4000,
        description="User question text",
        examples=["What is the capital of France?"],
    )
    context: dict[str, Any] | None = Field(
        default=None,
        description="Optional context to help answer the question",
    )
    metadata: dict[str, str] | None = Field(
        default=None,
        description="Optional client metadata (e.g. session_id, source)",
    )


class AnswerItem(BaseModel):
    """A single structured answer fragment."""

    key: str = Field(..., description="Semantic key for this answer part")
    value: Any = Field(..., description="Answer value for the key")
    confidence: float = Field(
        default=1.0,
        ge=0.0,
        le=1.0,
        description="Confidence score between 0 and 1",
    )


class QuestionResponse(BaseModel):
    """Structured result returned for a user question."""

    request_id: str = Field(
        default_factory=lambda: str(uuid4()),
        description="Unique id for this request",
    )
    status: QuestionStatus = Field(
        default=QuestionStatus.SUCCESS,
        description="Processing status",
    )
    question: str = Field(..., description="Echo of the original question")
    summary: str = Field(..., description="Short natural-language summary")
    answers: list[AnswerItem] = Field(
        default_factory=list,
        description="Structured answer items",
    )
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        description="UTC timestamp when the response was created",
    )
    metadata: dict[str, str] | None = Field(
        default=None,
        description="Optional response metadata",
    )


class HealthResponse(BaseModel):
    """Health check payload."""

    status: str = "ok"
    app_name: str
    version: str
