from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Hello my name is Sarita"}

@app.post("/")
def read_root(name: str, age: int):
    return {"name": name, "age": age}