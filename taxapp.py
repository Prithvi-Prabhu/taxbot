from fastapi import FastAPI
from pydantic import BaseModel
from tax_qa_local import get_answer
import uvicorn
from fastapi.middleware.cors import CORSMiddleware

taxapp = FastAPI()

# Allow CORS (for your React + Node apps)
taxapp.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Query(BaseModel):
    question: str

@taxapp.post("/ask")
async def ask_question(req: Query):
    answer = get_answer(req.question)
    return {"answer": answer}

if __name__ == "__main__":
    uvicorn.run(taxapp, host="0.0.0.0", port=5000)
