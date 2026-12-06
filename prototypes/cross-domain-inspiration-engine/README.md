# WGsA 跨界灵感引擎（Cross-Domain Inspiration Engine）
## 界面预览

| Stage 1 | Stage 2 | Stage 3 |
| :---: | :---: | :---: |
| <img src="./assets/stage1.png" width="260" /> | <img src="./assets/stage2.png" width="260" /> | <img src="./assets/stage3.png" width="260" /> |

## 模块定位

本模块是 `human-ai-thought-clarification-lab` 的核心交互工作台原型之一，旨在突破传统“单轮问答”模式，通过**跨书碰撞**、**概念路径**与**书证链条**的交互串联，帮助创作者与研究者在研究和写作中跳出惯性思维。

## 核心机制

- **跨书碰撞**：在不同文献与主题之间建立非显性关联，触发跨领域联想。
- **概念路径**：可视化呈现概念从触发、演化到澄清的推导脉络。
- **书证链条**：为灵感节点保留可回溯的文献出处与引用链，兼顾发散性与严谨性。

## 目录结构（建议）

```text
prototypes/cross-domain-inspiration-engine/
├── README.md        # 原型设计说明与使用方式
├── index.html       # 脱敏后的前端交互工作台原型
└── sample-data/     # 用于可复现演示的脱敏示例数据（可选）
```

## 脱敏说明

上传 `index.html` 与相关数据时，请确保：
1. 移除本机绝对路径（例如本地磁盘或引擎路径）；
2. 移除私人实验记录与敏感笔记内容；
3. 使用通用示例数据验证交互流程可正常打开与演示。
