# Human–AI Thought Clarification Lab
### 人机协作思维澄清实验室

An experimental laboratory exploring how **interactive interfaces**, **physical metaphors**, and **Research through Design (RtD)** support Human–AI collaborative thought clarification—turning fragmented intuitions, personal notes, and ongoing thought streams into structured, traceable knowledge.

聚焦**人机交互界面、隐喻与思维澄清工作流**的实验仓库，探索如何通过交互机制将知识激活并转化为灵感，帮助研究者与创作者跳出惯性思维，把碎片化的直觉、个人笔记与持续演进的思想动态转化为结构化、可追溯的知识形态。

---

## Core Questions / 核心探索问题

- **Beyond Chat Bubbles / 超越聊天气泡**：How can spatial and tactile metaphors (e.g., hand-drawn notebooks, paper-cut affordances) externalize cognitive states more naturally than linear chat logs?
- **Thought Clarification & Living Streams / 思维澄清与动态思想流**：How can an AI collaborator help surface assumptions, map hidden connections across personal archives, and keep up with evolving personal thought dynamics without overwriting human agency?

---

## Core Modules & Prototypes / 核心模块与原型

本仓库围绕两条并行演进的核心原型主线展开：

### 01. Interactive Notebook & Personal Thought Stream (`limekhaki` × `notelimekhaki` × WGsA)
### 核心模块 01：思维澄清笔记本与个人思想动态（[`prototypes/notebook/`](./prototypes/notebook/)）

面向日常思考沉淀、问题拆解、结构化思维澄清与个人思想动态呈现的交互入口。

- **Design Metaphor / 设计隐喻**
  - **中文**：以手绘彩铅质感的线圈笔记本作为空间入口，将个人思想动态（`limekhaki` / `notelimekhaki`）与叙事世界观（Character L）封装在同一个物理隐喻载体中，替代传统的搜索框或节点列表。
  - **English**: Uses a hand-drawn colored-pencil spiral notebook as a spatial portal, unifying ongoing personal thought dynamics (`limekhaki` / `notelimekhaki`) and the narrative world (Character L) within a single physical metaphor instead of a conventional search bar or node list.
- **Interaction & State Affordances / 交互与状态线索**
  - **中文**：顶部状态栏标示当前叙事阶段（`STAGE 01 · NOTEBOOK`）与系统活性（`生态运行中`），并提供「重播」与「直达世界」快捷控制；底部以纸片质感 `OPEN` 按钮引导用户“穿入笔记本，观察世界生长”。
  - **English**: Top controls display the current narrative stage (`STAGE 01 · NOTEBOOK`) and live system status, alongside quick actions for replay and direct world entry; a paper-cut `OPEN` button invites users to step inside the notebook and observe the world growing.

### 02. WGsA Cross-Domain Inspiration Engine (`prototypes/cross-domain-inspiration-engine/`)
### 核心模块 02：WGsA 跨界灵感引擎（[`prototypes/cross-domain-inspiration-engine/`](./prototypes/cross-domain-inspiration-engine/)）

将跨书碰撞、概念路径与书证链条串联起来的交互工作台原型，把知识库文献与意义实验室创作场景连接起来，打破惯性的线性检索，辅助思维发散与澄清。

- **Cross-Domain Concept Collision / 跨领域概念碰撞**
  - **中文**：从哲学、认知科学、社会学与个人笔记库中提取异质概念节点，主动制造远距离语义联结，激发非共识性的研究与创作切口。
  - **English**: Extracts heterogeneous concept nodes across philosophy, cognitive science, sociology, and personal notes to surface distant semantic associations and non-obvious creative angles.
- **Traceable Evidence Chains / 可追溯的书证与概念路径**
  - **中文**：每一次灵感发散均保留完整的概念演化路径与原始文献切片来源（Source Attribution），确保创意跳跃始终锚定在可核查的知识依据之上。
  - **English**: Preserves explicit concept trails and source citations behind every associative leap, keeping creative divergence anchored in verifiable textual evidence.
- **Creative Translation & Prototyping / 从概念到叙事与装置的转译**
  - **中文**：为 WGsA 意义实验室提供从“理论概念 → 物理隐喻 → 交互与叙事原型”的思维脚手架，支持人在回路（Human-in-the-loop）的持续澄清与迭代。
  - **English**: Serves as a cognitive scaffolding tool for the WGsA Meaning Lab, bridging theoretical concepts, physical metaphors, and interactive/narrative prototypes through iterative human-in-the-loop clarification.

### 03. WGsA Meaning Lab (`prototypes/meaning lab/`)
### 核心模块 03：WGsA 意义实验室（Meaning Lab）([`prototypes/meaning lab/`](./prototypes/meaning%20lab/))

围绕意义实验室构建的原型模块，包含角色 L 交互终端与 Local RAG 网络搭建更新，支持高精度语义检索与混合推理工作流。
- **Character L Interactive Terminal / 角色 L 交互终端**
  - **中文**：提供面向角色 L 的专用交互终端界面，支持沉浸式对话澄清与实验室场景联动。
  - **English**: Provides a dedicated interactive terminal for Character L, enabling immersive dialogue clarification and lab scenario integration.
- **Local RAG Network Setup Update / Local RAG 网络搭建更新**
  - **中文**：集成 FastAPI 本地桥接、LanceDB 两句精准检索与云端/本地双轨推理能力，实现低延迟且可追溯的知识增强响应。
  - **English**: Integrates a FastAPI local bridge, LanceDB two-sentence precision retrieval, and cloud/local dual-track reasoning for low-latency, traceable knowledge-augmented responses.  

---

## Repository Boundaries / 仓库职责边界

- **`edge-memory-lab`**：聚焦端侧模型、向量检索与三层记忆架构。
- **`human-ai-thought-clarification-lab`（本仓库）**：聚焦人机交互界面、隐喻设计与思维澄清工作流。

## Privacy & Reproducibility / 脱敏与可复现规范

- 仓库内仅保留脱敏后的前端交互结构、示例数据与说明文档。
- 提交前请剥离本机绝对路径与私人实验记录，确保原型可独立复现与展示。

## License

[MIT](./LICENSE)

---

### Research & Design Logs | 研究与设计日志
* **[Devlog (`DEVLOG.md`)](./DEVLOG.md)** — Iterative updates on spatial architecture and diegetic prototypes.
* **[Design Rationale (`docs/design_rationale.md`)](./docs/design_rationale.md)** — Theoretical defense slices bridging cognitive decentering, atmospheric affordances, and RtD artifacts.
