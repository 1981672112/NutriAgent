# NutriAgent AI

**AI Nutrition Knowledge & Assessment Assistant**  
一个面向求职作品集的、可本地部署的营养知识与评估辅助 Agent 项目。

> **安全边界**：本项目是工程学习与求职演示项目，不是医疗器械或临床决策系统。使用合成数据和可核验的公开资料；不提供诊断、治疗或个体化医疗处方。涉及临床含义的输出必须标记证据与不确定性，并由具备资质的专业人员审核。

## 项目目标

构建一套能展示 RAG、Agent、Python 后端和 AI Engineering 能力的完整应用：

- 多格式知识文档导入、解析、切分、索引与版本管理
- Dense + 全文/BM25 检索、RRF 融合、可选 Reranker
- LangGraph 工作流：问题分类、知识检索、规则计算、工具调用和人工审核节点
- 营养相关结构化计算与规则工具（只实现有明确公开依据的演示规则）
- FastAPI、PostgreSQL/pgvector、Redis/Celery、Streamlit
- RAG / Agent 评测、Bad Case 回归、Trace、Guardrail
- Docker Compose、Pytest、GitHub Actions 和项目文档

## 当前状态

- [x] 项目定位与安全边界确定
- [x] 初始目录与学习/面试资料区建立
- [ ] Phase 0：本地开发环境与 Git 初始化
- [ ] Phase 1：最小 RAG 垂直闭环
- [ ] Phase 2：多格式解析与知识入库
- [ ] Phase 3：检索质量优化
- [ ] Phase 4：LangGraph Agent 与工具调用
- [ ] Phase 5：AI Eval、Bad Case、Trace、Guardrail
- [ ] Phase 6：后端工程化、异步任务和部署
- [ ] Phase 7：进阶多 Agent / MCP（选做）

## 目标技术栈

| 层 | 技术 | 用途 |
|---|---|---|
| 语言/环境 | Python 3.12、uv | 运行环境和依赖锁定 |
| API | FastAPI、Pydantic v2 | HTTP API、数据校验 |
| LLM/RAG | LangChain、Ollama、BGE-M3 | 模型调用、Embedding |
| Agent | LangGraph | 状态、节点、边、工具路由 |
| 文档 | Docling + 专用解析器 | 多格式解析与来源保留 |
| 数据 | PostgreSQL、pgvector、SQLAlchemy、Alembic | 业务数据、向量、迁移 |
| 检索 | PostgreSQL FTS/BM25 基线、RRF、Reranker | 混合检索 |
| 后台任务 | Redis、Celery | 耗时导入和索引任务 |
| UI | Streamlit | 求职演示界面 |
| 评测/观测 | 自定义指标、Ragas、Langfuse | 检索/生成/Agent 评估与追踪 |
| 质量/部署 | Pytest、Ruff、Docker Compose、GitHub Actions | 测试、规范、部署、CI |

技术按阶段引入，不在 Phase 0 一次安装全部依赖。第一版优先保持可运行、可解释。

## 快速开始

当前是项目骨架，运行入口和服务将在 Phase 0/1 中逐步实现。开发环境基线：

1. 安装 Python 3.12。
2. 安装 uv。
3. 克隆仓库并执行 `uv sync`。
4. 复制 `.env.example` 为 `.env`，填写本机配置；不要提交 `.env`。

具体命令会在 `docs/development/setup.md` 随阶段更新。

## 文档导航

- `docs/architecture/`：系统架构和数据流
- `docs/decisions/`：架构决策记录（ADR）
- `docs/learning/`：学习地图、概念笔记、每次学习记录、排错记录
- `docs/interview/`：项目讲解、面试题库、回答草稿
- `docs/experiments/`：检索/模型/提示词实验
- `evals/`：评测数据集、运行结果和报告
- `docs/development/`：本地环境、开发规范和运行手册

## 如何贡献/如何学习

每次新增功能，至少留下：

1. 一个可以运行或可验证的实现；
2. 对应测试；
3. 对应学习笔记或架构决策（当涉及新概念/设计选择时）；
4. 一段能在面试中解释“为什么这样设计”的简短说明。

详见 [`docs/learning/README.md`](docs/learning/README.md)。
