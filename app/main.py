
from fastapi import FastAPI

app = FastAPI(title="Digital Banking Management System", 
              description="REST API for managing banking operations.", 
              version="0.1.0", )


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok"}
