"""
FastAPI приложение для анализа текста.

Предоставляет эндпоинты:
- /stats — статистика по словам (количество, уникальные, топ частотных)
- /analyze — проверка на палиндром и анаграмму
- /health — проверка работоспособности сервиса
"""

from fastapi import FastAPI
from .schemas import HealthResponse, StatsResponse, StatsRequest, AnalyzeResponse, AnalyzeRequest, PredictRequest, PredictResponse
import algorithms as algs
import pandas as pd
from catboost import CatBoostClassifier


app = FastAPI(title='Text analysis API', version='1.0')
model = CatBoostClassifier()
model.load_model('churn_model.cbm')

@app.post('/stats', response_model=StatsResponse)
def stats(text: StatsRequest) -> StatsResponse:
    counts, unique, most_common = algs.count_words(text.content)

    return StatsResponse(
        word_count=counts,
        unique_word_count=unique,
        most_common=most_common
    )


@app.get('/health', response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(
        status='ok',
        version=app.version
    )    


@app.post("/analyze", response_model=AnalyzeResponse)
def analyze_text(payload: AnalyzeRequest) -> AnalyzeResponse:
    
    main_text = payload.text
    second_text = payload.compare_text
    
   
    palindrome = algs.is_palindrome(main_text)
    anagram = algs.is_anagram(main_text, second_text)
    
    return AnalyzeResponse(
        is_palindrome=palindrome,
        is_anagram=anagram
    )

@app.post('/predict', response_model=PredictResponse)
def predict(data: PredictRequest):
    df = pd.DataFrame([data.model_dump()])

    predict = int(model.predict(df)[0])
    predict_proba = float(model.predict_proba(df)[0][1])

    return PredictResponse(
        predict=predict,
        predict_proba=predict_proba
    )