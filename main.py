import os
from fastapi import FastAPI
 
app = FastAPI(title="Deployed Student API")
 
@app.get("/")
def home():
    return {"message": "My FastAPI application is deployed"}
 
@app.get("/health")
def health():
    return {"status": "healthy"}
