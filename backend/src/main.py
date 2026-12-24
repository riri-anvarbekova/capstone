from fastapi import FastAPI

app = FastAPI()

class Avatar(BaseModel):
    id : str
    name : str
    description : str
    style: str
    language: list[str]
    image_url: str
@app.get("/api/health")
def api_health():
    return {"status": "ok"}