from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    """Returns the service's welcome message."""
    return {"message": "Foreman engineering test"}
