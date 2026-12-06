from fastapi import FastAPI
from typing import Annotated
from pydantic import BaseModel, Field
from app.db import fetch_open_requisitions
import datetime
from anthropic import Anthropic
import os
from dotenv import load_dotenv



load_dotenv() 
api_key=os.getenv("ANTHROPIC_API_KEY")
app = FastAPI()
client = Anthropic(api_key=api_key)

class Question(BaseModel):
    question: str
    received_date: datetime.date

class RequisitionStatus(BaseModel):
    req_id: str
    title: str
    recruiter: str
    days_open: int
    sla_days: int

class LLMResponse(BaseModel):
    answer: str = Field(length=(1, 200), description="The answer to the question")
    at_risk: list[RequisitionStatus]
    as_of: datetime.date
    
    

@app.get("/requisitions")
async def get_open_requisitions():
    return fetch_open_requisitions()

@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.post("/ask")
async def ask_question(question: Question):
    requisitions = fetch_open_requisitions()
    print(requisitions, question.received_date)
    response = client.messages.parse(
        max_tokens=3072,
        messages=[
            {
                "content":f"Determine open requisitions that will breach the time-to-fill SLA as per user selected date. Question is {question.question}. User might give vague instructions (next friday, end of week) so determine date relative to message received date (ex. next friday means determining todays day of week, and find the next friday's date). message received at {question.received_date}. The open requisitions are: {requisitions}. ",
                "role": "user",
            }
        ],
        model="claude-haiku-5-5",
        output_format=LLMResponse
    )
    print(response.parsed_output)
    # Here you would implement the logic to process the question and generate a response.
    # For demonstration purposes, we'll just return the question back.
    return {"answer": response.parsed_output}
    
    
@app.get("/health")
async def health_check():
    return {"status": "ok"}