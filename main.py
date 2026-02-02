from fastapi import FastAPI
from models import User

app = FastAPI(
    title="My First FastAPI Project",
    description="Learning FastAPI with Swagger",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "Welcome to FastAPI 🚀"}


@app.get("/hello/{name}")
def say_hello(name: str):
    return {"greeting": f"Hello {name}"}


@app.post("/users")
def create_user(user: User):
    return {
        "message": "User created successfully",
        "user": user
    }
