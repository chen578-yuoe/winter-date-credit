from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# 允许跨域请求（非常重要：因为我们的前端是直接双击打开的 HTML 文件，属于不同的“源”）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 允许所有来源
    allow_credentials=True,
    allow_methods=["*"],  # 允许所有请求方法 (GET, POST等)
    allow_headers=["*"],  # 允许所有请求头
)

# 1. 定义前端传过来的数据格式（相当于给数据定规矩）
class EvaluationRequest(BaseModel):
    name: str
    tree_age: str
    storage: int
    has_order: str

# 2. 接收前端请求的接口地址（路由）
@app.post("/evaluate")
async def evaluate_credit(data: EvaluationRequest):
    # 3. 核心评估逻辑
    # 规则：如果树龄在 4-20 年（盛果期） 且有稳定订单
    if data.tree_age == "4-20" and data.has_order == "yes":
        return {
            "rating": "AAA级 极优",
            "limit": "¥ 100,000",
            "advice": f"尊敬的{data.name}，您的冬枣处于高产期且有稳定订单，符合最高授信标准，建议给予重点信贷支持！"
        }
    else:
        return {
            "rating": "AA级 良好",
            "limit": "¥ 50,000",
            "advice": f"尊敬的{data.name}，您的经营状况平稳，具备基础还款能力，建议给予标准额度授信。"
        }

# 启动服务器的代码
if __name__ == "__main__":
    import uvicorn
    # 运行在本地 8080 端口 (改为 8080 避免 8000 端口被占用)
    uvicorn.run(app, host="127.0.0.1", port=8080)
