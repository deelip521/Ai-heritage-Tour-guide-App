"""Heritage Quiz schemas."""

from datetime import datetime
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class QuizQuestionCreate(BaseModel):
    question_text: str = Field(..., min_length=5)
    options: List[str] = Field(..., min_length=2, max_length=6)
    correct_option_index: int = Field(..., ge=0, le=5)
    explanation: str
    difficulty: str = "medium"
    source_reference: str = "Heritage Guide Knowledge Base"


class QuizQuestionPublic(BaseModel):
    id: int
    question_text: str
    options: List[str]
    difficulty: str

    model_config = {"from_attributes": True}


class QuizQuestionAdmin(QuizQuestionPublic):
    correct_option_index: int
    explanation: str
    source_reference: str


class QuizSummary(BaseModel):
    id: int
    title: str
    description: str
    category: str
    difficulty: str
    destination_id: Optional[int] = None
    is_ai_generated: bool
    question_count: int = 0
    created_at: datetime

    model_config = {"from_attributes": True}


class QuizDetail(QuizSummary):
    questions: List[QuizQuestionPublic] = Field(default_factory=list)


class QuizSubmitRequest(BaseModel):
    answers: Dict[int, int]  # question_id -> selected_option_index


class QuizAnswerFeedback(BaseModel):
    question_id: int
    question_text: str
    selected_option_index: Optional[int]
    correct_option_index: int
    is_correct: bool
    explanation: str
    source_reference: str


class QuizSubmitResponse(BaseModel):
    attempt_id: Optional[int] = None
    quiz_id: int
    quiz_title: str
    score: int
    total_questions: int
    percentage: float
    feedback: List[QuizAnswerFeedback]


class QuizAttemptResponse(BaseModel):
    id: int
    quiz_id: int
    quiz_title: str = ""
    score: int
    total_questions: int
    percentage: float
    completed_at: datetime

    model_config = {"from_attributes": True}


class AIQuizGenerateRequest(BaseModel):
    destination_id: Optional[int] = None
    topic: str = Field(default="Indian Heritage & Architecture", max_length=160)
    difficulty: str = Field(default="medium", pattern="^(easy|medium|hard)$")
    num_questions: int = Field(default=5, ge=3, le=10)
