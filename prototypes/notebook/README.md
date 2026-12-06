# 笔记本原型（Thought Clarification Notebook — Limekhaki）

作为 `human-ai-thought-clarification-lab` 的两条核心原型主线之一，本模块探索如何以**「手绘笔记本」**为交互隐喻，将日常零散的念头拆解、沉淀并展开为一个可生长的思维澄清空间。

## 界面预览

| 封面入口 | 探索空间 |
| :---: | :---: |
| <img src="./assets/stage1.png" height="280" /> | <img src="./assets/stage2.png" height="280" /> |

## 四阶段交互演进（Stage 01 – Stage 04）

原型通过四个连续的状态阶段，模拟从“翻开一本实体笔记本”到“进入一个持续运转的思考空间”的过渡：

1. **Stage 01 · Notebook（封面入口）**  
   悬浮的手绘笔记本封面（`notebook-cover.png`）与 `OPEN` 贴纸按钮，点击封面或按钮即可穿入书页。
2. **Stage 02 · Unfolding（纸片舒展）**  
   三层不规则彩铅纸片向外散开、封面淡出，将中心视野留白给即将生长的念头。
3. **Stage 03 · Growing（碎片游离）**  
   8 个手撕纸条碎片节点（如「未命名的风」「镜面折射」「时间切片」「微弱回声」）从中心向四周游离，并触发首次偶发连线。
4. **Stage 04 · Living World（生态运行）**  
   四个探索空间卡片完整展开，正中央保留极简「生长原点（Origin）」印记（点击可合上书页回到封面）。系统会定时在碎片间触发**偶发连线**、**纸页微呼吸**与**节点微光**，也可通过顶部控制栏随时**重播**、**直达世界**或**暂停生态循环**。

## 四个探索空间

- **01 · Wandering（漂浮领地 / Floating Territories）**：允许尚未成形的念头停靠，不必急着把每阵风钉上地图。
- **02 · Gazing（映照室 / The Reflective Chamber）**：观看情绪、语言与观察角度之间的缝隙。
- **03 · Seeking（无限剖面 / The Infinite Cross-section）**：切开时间与概念，在半透明切片里继续生长。
- **04 · Attuning（共鸣场 / The Resonance Field）**：在留白与回声之间保留适度的呼吸节奏。

## WGsA 意义实验室夹层入口

页面底部常驻「**掀开夹层 · WGsA**」入口，作为笔记本的后台叙事夹层，连接角色 L 的第四面墙旁白与历史写作归档，并与 [`cross-domain-inspiration-engine`](../cross-domain-inspiration-engine/) 形成“日常思维入口 ↔ 跨界实验工作台”的联动。

## 目录结构

```text
prototypes/notebook/
├── README.md           # 原型设计说明与交互指南
├── index.html          # 纯原生 HTML/CSS/JS 四阶段交互原型
├── notebook-cover.png  # 透明底手绘笔记本封面素材
└── assets/             # 界面预览截图
