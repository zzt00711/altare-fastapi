from fastapi import FastAPI
from pydantic import BaseModel
import os, time

app = FastAPI(title="FastAPI on Altare")
START = time.time()


@app.get("/")
def root():
    return {"service": "fastapi-altare", "status": "ok"}


@app.get("/health")
def health():
    return {"status": "healthy", "uptime_sec": round(time.time() - START, 1)}


class EchoIn(BaseModel):
    message: str


@app.post("/api/echo")
def echo(p: EchoIn):
    return {"echo": p.message, "at": time.strftime("%Y-%m-%d %H:%M:%S")}


@app.get("/api/items")
def items():
    return [{"id": i, "name": f"item-{i}"} for i in range(1, 11)]


if __name__ == "__main__":
    import uvicorn
    # Altare 自动注入 PORT 环境变量（监听 0.0.0.0:$PORT 才能对外暴露）
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
