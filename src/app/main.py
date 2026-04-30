from fastapi import FastAPI, HTTPException

from src.app.schemas import ExtractRequest, ExtractResponse

app = FastAPI(
    title="Extractor & Classifier Studio",
    description="P1 da jornada eng_ia. Recebe texto e devolve JSON estruturado e validado.",
    version="0.1.0",
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/extract", response_model=ExtractResponse)
def extract(payload: ExtractRequest) -> ExtractResponse:
    raise HTTPException(
        status_code=501,
        detail="not implemented yet, comes in the MVP step (semana 1)",
    )
