# WGsA 意义实验室（Meaning Lab）

作为 `human-ai-thought-clarification-lab` 的核心原型模块之一，本目录聚焦 **WGsA 意义实验室**与角色 **L** 的交互终端落地，结合「本地轻量向量检索 + 本地/云端双轨推理」网络架构，在 8GB 统一内存设备（Apple Silicon M1）上兼顾低 Token 消耗与可追溯的灵感生成。

## 网络搭建更新（Local RAG 桥接与双轨推理架构）

### 1. 系统架构与数据流

```text
Browser Terminal (wgsa_l_terminal.html / l_rag_test.html)
        │  HTTP POST /api/search & SSE
        ▼
FastAPI Local Bridge (server.py @ http://127.0.0.1:8000)
        ├──▶ Ollama Daemon (:11434) — bge-m3 (向量检索) / qwen2.5:3b (边缘推理)
        └──▶ Local LanceDB — 1–2 句高相关书摘原句抽取
```

- **前端交互层**：先通过 `l_rag_test.html` 验证本地 LanceDB 检索接口与结构化输出格式，随后并入主控终端 `wgsa_l_terminal.html`（含 Canvas 示波器波形动效、SSE 打字机流式输出、来源胶囊 Citation Pill 与 `AbortController` 中止控制）。
- **本地桥接服务（`server.py`）**：基于 FastAPI，配置 CORS 跨域支持与 `pydantic.BaseModel` 数据校验，运行于 `http://127.0.0.1:8000`。
- **检索精简与 Token 控制（`POST /api/search`）**：调用本地 Ollama `bge-m3` 计算查询向量并检索 LanceDB，将原先返回整段切片改为**中英文断句拆分 + 最多提取 1–2 句核心书摘原句**，作为 `[环境观测碎片]` 注入 Prompt，避免多轮对话上下文膨胀带来的 Input Token 消耗。
- **双轨推理模式**：
  - **云端实验轨道**：前端携带精简后的 2 句书摘与角色 L System Prompt，请求云端模型并返回 JSON 结构化输出（正文、联想跳跃、词库与波形状态标签），直接驱动前端动效与来源胶囊渲染。
  - **本地边缘轨道**：后端调用本地 Ollama `qwen2.5:3b`（`keep_alive="10s"`、`num_ctx=2048`），通过 SSE 流式输出并附带来源胶囊，适配 8GB 内存设备防卡顿。

## 角色 L 设定与种子独白规范

- **语气边界与结构化输出**：角色 L 保持冷静、具象、带解剖感的哲学思辨节奏，拒绝说教与模板化客套；通过 JSON Structured Output 稳定输出结构化字段。
- **种子独白语料（Seed Monologues）**：按 `【情境】【独白】【跳跃】【词库】` 格式积累 50+ 条结构化独白，同时作为 System Prompt 的 Few-shot 锚点与后续轻量 3B 离线模型微调语料。

## 目录结构

```text
prototypes/meaning lab/
├── README.md          # 架构说明、网络搭建更新与运行指南
├── server.py          # 脱敏版 FastAPI 本地检索桥接服务（支持 1–2 句精准抽取）
└── requirements.txt   # Python 依赖清单
```

## 快速启动与端口排错

1. 在已激活的 Python 虚拟环境中安装依赖：
   ```bash
   pip install -r requirements.txt
   ```
2. 通过环境变量指定本地 LanceDB 路径后启动服务：
   ```bash
   export LANCEDB_PATH="/path/to/your/lancedb"
   uvicorn server:app --host 127.0.0.1 --port 8000
   ```
3. 若重启服务时出现 `Address already in use`（8000 端口被占用），先释放端口再重启：
   ```bash
   lsof -ti:8000 | xargs kill -9
   ```

## 脱敏与本地隔离声明

公开仓库仅保留架构说明与脱敏后的通用桥接模板，不上传本机绝对路径、私有 LanceDB 向量库与个人书摘/独白原始语料。
