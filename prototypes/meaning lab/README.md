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
├── l_rag_test.html  # 功能验证沙盒：Top-2 书摘抽取与角色 L JSON 联调测试页
└── wgsa_l_terminal.html # 前端交互终端原型（支持在线 RAG 流式与离线沙盒双模）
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
4. 直接用浏览器打开前端终端 `wgsa_l_terminal.html`：
   - 双击 `prototypes/meaning lab/wgsa_l_terminal.html` 或通过浏览器 `File -> Open File` 直接打开即可使用（零构建依赖）。
   - 若本地 `127.0.0.1:8000` 后端已启动，终端将自动连接 `/stream_chat` 进入在线流式模式（`MODE: LOCAL RAG STREAM`）；若未启动本地服务，则自动降级进入离线沙盒模式（`MODE: SANDBOX FALLBACK`）。

## 前端交互终端设计（wgsa_l_terminal.html）

- **深色实验室监测风格与暖橙/琥珀主调**：采用 `#0c0d10` 深色网格底纹与半透明毛玻璃终端面板，搭配暖橙/琥珀色（`#f8c392`）作为主视觉强调色，营造实验监测仪器的沉浸氛围（附带基于 Web Audio API 的 58Hz 低频环境音开关）。
- **Canvas 心电/示波器动态波形**：顶部内置 `#waveCanvas` 实时绘制双正弦叠加示波波形；空闲时保持平稳低幅波动，在流式响应或离线打字机输出期间动态拉高 `waveIntensity` 与推进步长，直观反馈信号脉冲。
- **打字机流式渲染与来源胶囊（Source Badges）**：消息气泡顶部自动渲染 `sources` 胶囊标签（悬停可查看匹配原句摘要），正文通过打字机节奏逐字/逐块流式追加并附带闪烁光标。
- **三态状态机与 `AbortController` 中止控制**：明确划分 `IDLE`、`SEARCHING`、`STREAMING` 三态状态机，联动顶部状态指示灯颜色、输入框禁用态与 `SEND`/`STOP` 按钮显隐；支持通过 `AbortController` 随时中断正在进行的网络流或离线输出，并记录 `[TERMINATED BY OPERATOR]`。
- **在线/离线双模回退机制**：默认向本地 `127.0.0.1:8000` 的 `/stream_chat` 接口发起流式检索对话；当本地 8000 端口未响应或请求异常（非用户主动中止）时，无缝回退至内置 `SANDBOX_SEEDS` 离线种子独白池，确保纯静态环境亦可完整演示。
- **演进路线（从纯前端原型到合并 `l_rag_test.html` `top_k=2` 策略）**：从早期仅依赖本地种子独白池的纯前端单文件原型起步，逐步演进为融合 `l_rag_test.html` 中的 `top_k = 2` 轻量化检索策略——每次仅抽取最核心的 2 句原句切片作为引信与来源胶囊，在控制上下文冗余的同时保留语义张力与双模可用性。


## WGsA 角色 L × 本地 LanceDB 书库联调（`l_rag_test.html`）

本模块采用「**功能验证沙盒（`l_rag_test.html`）→ 正式交互终端（`wgsa_l_terminal.html`）**」的两段式演进：

- **联调链路（PoC）**：前端输入情境 → 调用 `POST http://127.0.0.1:8000/api/search`（本地 LanceDB + `bge-m3`）→ 固定提取 **Top 2** 书摘原句 → 拼装角色 L JSON 结构化 Prompt → 调用 Gemini API（或离线兜底模拟）返回 `state`、`monologue`、`leap`、`lexicon` 字段。
- **为什么限制为 Top 2 句**：既控制多轮对话的 Input Token 消耗，又避免冗长切片淹没角色声线、缓解输出同质化，用最精简的书证原句触发隐喻漂移。
- **与 `wgsa_l_terminal.html` 的分工**：`l_rag_test.html` 负责极简逻辑与 JSON 字段排查；验证成熟后将 `top_k=2` 检索策略反哺合并进正式交互终端 `wgsa_l_terminal.html`。
## 脱敏与本地隔离声明

公开仓库仅保留架构说明与脱敏后的通用桥接模板，不上传本机绝对路径、私有 LanceDB 向量库与个人书摘/独白原始语料。
