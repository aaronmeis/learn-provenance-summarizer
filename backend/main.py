from fastapi import FastAPI

app = FastAPI(title="Provenance Summarizer API")

@app.get("/")
async def root():
    return {"message": "Provenance Summarizer active"}

@app.post("/summarize")
async def summarize(doc: dict):
    return {"summary": "Grounded summary", "claims": [{"id": 1, "text": "Claim text", "evidence": "ref-1"}]}
