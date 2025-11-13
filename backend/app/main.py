"""
主应用程序文件
"""
from fastapi import FastAPI # 导入 FastAPI 框架
from app.routers import students # 导入学生路由模块
from fastapi.middleware.cors import CORSMiddleware 

app = FastAPI()

# 允许前端访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 允许所有来源访问
    allow_credentials=True,
    allow_methods=["*"],  # 允许所有 HTTP 方法
    allow_headers=["*"],  # 允许所有 HTTP 头
)

app.include_router(students.router)

@app.get("/")
def root():
    """
    根路由, 返回简单的欢迎消息
    :return: 欢迎消息字典
    """
    return {"message": "Student Management API"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)  # 启动 FastAPI 应用, 0.0.0.0 表示允许所有 IP 访问, 开放在 8000 端口