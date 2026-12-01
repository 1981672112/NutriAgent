# 系统总体架构（初始设计）

## 逻辑分层

```mermaid
flowchart TB
    U[用户 / Streamlit] --> API[FastAPI API Layer]
    API --> APP[Application Services]
    APP --> G[LangGraph Agent]
    G --> RAG[RAG Knowledge Engine]
    G --> TOOLS[Domain Tools]
    RAG --> PARSE[Parser / Normalizer / Chunker]
    RAG --> RET[Dense + Full-text + RRF + Reranker]
    PARSE --> DB[(PostgreSQL + pgvector)]
    RET --> DB
    TOOLS --> RULES[营养计算与规则服务]
    TOOLS --> DB
    API --> JOB[Redis + Celery Jobs]
    JOB --> PARSE
    G --> TRACE[Langfuse / Trace]
    EVAL[Offline Evaluation] --> RAG
    EVAL --> G
```

## 模块责任

- **API Layer**：HTTP 请求/响应、认证依赖、参数校验、SSE；不直接写检索或 Agent 业务逻辑。
- **Application Services**：组织用例，例如上传文档、发起问答、查询任务。
- **Ingestion**：解析、规范化、切分、去重、版本化、入库。
- **RAG Engine**：检索、融合、重排、上下文构造、引用数据。
- **Agent**：使用显式状态和节点编排 RAG、业务工具与人工审核。
- **Domain Tools**：确定性计算、规则校验、受限数据查询；LLM 不自行编造计算结果。
- **Persistence**：PostgreSQL 保存业务/会话/文档数据，pgvector 保存向量；Redis 只承担队列/缓存等用途。
- **Evaluation/Observability**：记录数据集、配置、输出、分数、Trace 和 Bad Case。

## 关键数据流

### 文档入库

上传 → 校验文件类型/大小/Hash → 保存原件 → 创建任务 → Parser → Normalizer → Chunker → Embedding → PostgreSQL/pgvector → 状态完成。

### 问答

用户问题 → 身份与 Workspace 检查 → 意图/查询处理 → Hybrid Retrieval → Rerank → 构建证据上下文 → LangGraph 选择工具/生成 → 引用校验与安全检查 → 返回答案和来源。

## 安全与领域边界

- 仅使用合成用户信息和公开、可追溯的资料作为演示输入。
- 所有知识条目保留来源、发布日期/版本、适用范围和解析位置。
- 不让 LLM 自行计算医学指标；计算由 Python 工具执行并带单位、输入和公式来源。
- 不生成诊断或治疗结论；高风险/不确定请求提示寻求专业人员意见。
- 方案内容是待审核草案，不能自动执行或直接用于临床。
- 文件上传需要大小/类型限制、文件名清理、恶意文件防护；不得执行上传文件中的指令。
