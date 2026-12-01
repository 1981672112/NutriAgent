# NutriAgent 学习地图

| 主题 | 需要掌握的核心问题 | 对应项目位置 | 状态 |
|---|---|---|---|
| Python 工程结构 | src layout、模块导入、typing、异常、日志 | `src/nutriagent/` | 待学习/复习 |
| Pydantic v2 | Schema、Field、Validator、Settings | `api/`、`core/` | 待学习/复习 |
| LangChain | Model、Embeddings、Document、Retriever、Tool | `llm/`、`rag/` | 已有基础，需项目化 |
| 文档解析 | Loader、Docling、统一元数据、表格 | `ingestion/` | 待学习 |
| Chunking | 递归切分、结构切分、Chunk 元数据 | `ingestion/chunking/` | 已有基础，需实验 |
| Embedding | 向量维度、相似度、批量调用 | `rag/` | 已有基础，需深入 |
| pgvector | Vector、HNSW、过滤、全文检索 | `persistence/` | 待学习 |
| Hybrid Search | Dense、BM25/FTS、RRF | `rag/retrieval/` | 待学习 |
| Reranker | Cross-Encoder、候选集重排 | `rag/` | 待学习 |
| LangGraph | State、Node、Edge、条件路由、工具、Checkpoint | `agents/` | 从零学习 |
| Function Calling | Tool schema、参数校验、工具结果 | `agents/tools/` | 待学习 |
| Memory | Thread state、持久化、长期用户记忆边界 | `agents/` | 待学习 |
| FastAPI | Router、Depends、生命周期、SSE | `api/` | 待学习/复习 |
| SQLAlchemy | AsyncSession、Repository、事务 | `persistence/` | 有基础，需项目化 |
| Redis/Celery | 队列、任务状态、重试、幂等 | `workers/` | 待学习 |
| AI Eval | 数据集、指标、实验、回归 | `evals/` | 从零学习 |
| Agent Eval | Tool accuracy、goal success、trace | `evals/` | 从零学习 |
| Guardrail | 输入校验、权限、拒答、引用验证 | `safety/` | 待学习 |
| Docker/CI | 镜像、Compose、自动测试 | 根目录/`.github/` | 待学习 |

状态建议：未开始 / 学习中 / 已实现 / 已测试 / 能独立讲解。
