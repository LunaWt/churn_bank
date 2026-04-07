from pydantic import BaseModel, Field
from typing import Literal

class HealthResponse(BaseModel):
    status: str
    version: str


class StatsRequest(BaseModel):
    content: str = Field(min_length=1, max_length=10000, description='Текст для анализа')


class AnalyzeRequest(BaseModel):
    text: str
    compare_text: str


class AnalyzeResponse(BaseModel):
    is_palindrome: bool
    is_anagram: bool


class StatsResponse(BaseModel):
    word_count: int
    unique_word_count: int
    most_common: list[tuple[str, int]]


class PredictRequest(BaseModel):
    credit_score: int = Field(ge=100, le=1000, description='Кредитный рейтинг')
    country: str
    gender: Literal['Male', 'Female']
    age: int = Field(ge=18, le=100, description='Возраст')
    tenure: int = Field(ge=0, le=24, description='Количество месяцев в банке')
    balance: float = Field(ge=0, le=10000000000, description='Баланс')
    products_number: int = Field(ge=0, le=5, description='Количество продуктов в банке')
    credit_card: Literal[0, 1]
    active_member: Literal[0, 1]
    estimated_salary: float = Field(ge=0, le=100000000, description='Зарплата')


class PredictResponse(BaseModel):
    predict: int
    predict_proba: float