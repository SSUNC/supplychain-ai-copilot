from fastapi import FastAPI

app = FastAPI(
    title="SupplyChain AI Copilot",
    description="Enterprise Multi-Agent AI Copilot for Supply Chain",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to SupplyChain AI Copilot 🚀"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }