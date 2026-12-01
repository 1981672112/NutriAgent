# 项目路线图与阶段验收

## 总原则

采用“纵向闭环优先”：每个阶段都要形成可以运行、演示或测试的成果，不先搭一堆空目录。

## Phase 0 — 项目初始化与工程规范

**学习点：** Python 项目结构、uv、Git、配置管理、日志、pytest、Ruff。  
**交付物：** 可安装项目、环境说明、健康检查骨架、第一次 Git 提交、学习记录流程。  
**验收：** 新环境可安装；测试命令可执行；密钥不会进入 Git。

## Phase 1 — 最小 RAG 垂直闭环

**范围：** 先支持 Markdown/TXT/PDF 中的可提取文本。  
**流程：** 文件读取 → 统一 Document → 切分 → BGE-M3 Embedding → pgvector → Top-K 检索 → LLM 生成 → 来源引用。  
**交付物：** 可运行的 Python RAG 服务、最小 API、来源元数据、基础测试。  
**验收：** 一个问题能返回答案、引用文档和页码/段落定位；无相关证据时能明确拒答或说明证据不足。

## Phase 2 — 多格式导入与数据治理

**范围：** DOCX、PPTX、XLSX、CSV、HTML；Docling 与专用解析器按格式选择。  
**交付物：** Parser 接口/注册表、规范化 Document/Element schema、文件 Hash、文档状态和版本。  
**验收：** 每类样例都有解析测试；表格保留表头/行列/工作表来源；重复上传可识别。

## Phase 3 — 检索质量优化

**范围：** Dense、PostgreSQL 全文检索、RRF、可选 Reranker、Query Rewrite、Metadata Filter。  
**交付物：** 检索调试 API、评测样本、基线实验报告。  
**验收：** 对同一数据集比较 Dense、Sparse/FTS、Hybrid 和 Reranker；报告记录真实指标与参数。

## Phase 4 — LangGraph Agent

**范围：** 从单一有状态 Graph 开始：输入检查 → 意图路由 → RAG Tool / 规则计算 Tool / 结构化查询 Tool → 证据检查 → 答案输出。  
**学习顺序：** State → Node → Edge → Conditional Edge → Tool Calling → Checkpointer/Memory → Streaming/Human Review。  
**交付物：** 可查看执行步骤的 Agent、工具输入输出 schema、会话持久化。  
**验收：** 每个工具有单元测试；路由选择可评测；敏感/不确定任务走人工审核或安全回应。

## Phase 5 — AI Eval、Bad Case、Trace、Guardrail

**范围：** 检索评估、生成评估、Agent Tool/Goal 评估、回归集、Trace、输入输出规则。  
**交付物：** `evals/datasets/`、评测脚本、实验报告、Bad Case 库、Langfuse Trace。  
**验收：** 每次调整检索/Prompt/Agent 都能跑同一回归集；报告保留数据集版本、模型、Prompt 版本和时间。

## Phase 6 — 后端工程化与交付

**范围：** FastAPI v1、SQLAlchemy 2、Alembic、Redis/Celery、SSE、身份/Workspace 权限、Docker Compose、GitHub Actions。  
**交付物：** 文档异步任务、任务状态查询、API 文档、可复现部署、CI。  
**验收：** 大文件导入不阻塞请求；失败任务可追踪/重试；Workspace 数据隔离；CI 通过。

## Phase 7 — 进阶能力（可选）

**范围：** Plan & Execute、Human-in-the-loop、多 Agent/Subgraph、MCP Server/Client、MySQL 适配练习。  
**原则：** 只有在单 Agent 流程稳定且有明确业务收益后再加入多 Agent；不为简历堆技术。

## 两个岗位的完成策略

- **优先满足 10K 岗：** Phase 1–6 的 RAG、单 Agent、评测、Bad Case、Trace、Guardrail、Tools。
- **冲刺 15K 岗：** 在以上基础上完成 Phase 7 的 Plan/Execute 或多 Agent 子图，并强化架构设计、性能和故障处理说明。
