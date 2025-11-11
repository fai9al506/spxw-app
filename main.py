from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "SPXW App is running successfully!"}
