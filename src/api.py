from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="RFQ AI System API", version="0.1.0")

class RFQRequest(BaseModel):
    description: str

@app.post("/process_rfq")
async def process_rfq(request: RFQRequest):
    # Placeholder for RFQ processing
    return {"message": f"Processing RFQ: {request.description}"}

@app.get("/")
async def root():
    return {"message": "RFQ AI System API"}