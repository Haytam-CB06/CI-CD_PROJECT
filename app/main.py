from fastapi import FastAPI

app = FastAPI(
    title="FastAPI DevOps Lab",
    description="A simple FastAPI application for Docker and GitHub Actions CI/CD.",
    version="1.0.0",
)


@app.get("/")
def read_root():
    return {"message": "FastAPI CI/CD Pipeline Running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
