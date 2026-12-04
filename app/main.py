# app/main.py
from fastapi import FastAPI
app = FastAPI(title="PennilessTrack")
@app.get("/health")
def health():
  return {"status": "ok"}

@app.get("/version") 
def version():
  return {"version": "1.0.0"}

@app.get("/test")
def test():
  return {"message": "This is a test endpoint."}