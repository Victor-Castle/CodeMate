from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "CodeMate AI 后端服务已启动"}
