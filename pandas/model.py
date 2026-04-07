"""
Модуль для обучения CatBoost модели предсказания оттока клиентов банка.

Загружает данные из PostgreSQL, разделяет на train/val,
обучает модель с учетом категориальных признаков и оценивает качество.
"""

import pandas as pd
from dotenv import load_dotenv
from os import getenv
from numpy import argmax
from sqlalchemy import create_engine
from catboost import CatBoostClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import recall_score, precision_score, roc_auc_score


load_dotenv()
db_url = getenv('DATABASE_URL')

engine = create_engine(db_url)

df = pd.read_sql("SELECT * FROM bank_churn", engine)

# print(df['churn'].value_counts())
X = df.drop(columns=["churn", "customer_id"])
y = df["churn"]

X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.2,  random_state=42, shuffle=True, stratify=y
    )

cat_features = ['country', 'gender']

model = CatBoostClassifier(
    iterations=800,
    learning_rate=0.05,
    depth=5,
    l2_leaf_reg=3,
    loss_function="Logloss",
    auto_class_weights="SqrtBalanced",
    use_best_model=True,
    early_stopping_rounds=200,
    thread_count=-1,
    eval_metric="F1",
    verbose=100,
)


model.fit(
    X_train,
    y_train,
    eval_set=(X_val, y_val),
    cat_features=cat_features
)

y_proba = model.predict_proba(X_val)[:, 1]
y_pred = (y_proba > 0.5).astype(int)

print(recall_score(y_val, y_pred))
print(precision_score(y_val, y_pred))
print(roc_auc_score(y_val, y_pred))

model.save_model('churn_model.cbm')