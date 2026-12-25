from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def shopping_agent():
    return {"hello world!"}
