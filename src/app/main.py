from fastapi import FastAPI

app = FastAPI(title="Python Vibe API", version="0.1.0")

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

@app.get("/echo/{text}")
def echo(text: str) -> dict[str, str]:
    return {"echo": text}
