from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import random as rnd
from transformers import pipeline

app=FastAPI()

df=pd.read_csv("D:\\edutech\\edtech_adaptive_learning_dataset.csv")

class form_inp(BaseModel):
    user_id:int
    topic:str
    time_spent:int
    quiz_score:int
    preference:str
    feedback:str
    rating:int

class feedback(BaseModel):
    feedback:str

@app.get("/get_recommend")
def recommend(userid:int):
    user=df[df["user_id"]==userid]
    if user.empty:
        return {"message":"User Not Found"}
    visited_topics=user["topic"].unique().tolist()
    All_topics=df["topic"].unique().tolist()
    NotVisited=list(set(All_topics)-set(visited_topics))

    rec=rnd.sample(NotVisited,k=min(3,len(NotVisited)))
    return {"recommend":rec}

@app.post("/feedback")
def feedback_analysis(fb:feedback):
    ml=pipeline("sentiment-analysis")
    res=ml(fb.feedback)
    return {"Feedback":res[0]}



@app.post("/submit")
def submit_data(form: form_inp):
    global df
    new_entry = pd.DataFrame([form.dict()])
    df = pd.concat([df, new_entry], ignore_index=True)
    df.to_csv("D:\\edutech\\edtech_adaptive_learning_dataset.csv", index=False)
    return {"Message": "Data submitted successfully!"}
