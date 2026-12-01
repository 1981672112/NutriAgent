# 核心数据流

## Document Ingestion

```mermaid
sequenceDiagram
    participant User
    participant API as FastAPI
    participant Queue as Redis/Celery
    participant Parser
    participant Embed as Embedding Model
    participant DB as PostgreSQL/pgvector
    User->>API: 上传文档
    API->>API: 校验、Hash、创建文档记录
    API->>Queue: 提交入库任务
    API-->>User: 返回 document_id / job_id
    Queue->>Parser: 解析和规范化
    Parser->>Parser: Chunking + 元数据保留
    Parser->>Embed: 批量生成向量
    Embed-->>Parser: vectors
    Parser->>DB: 保存 chunks / embeddings
    DB-->>Queue: 完成
    Queue->>DB: 更新任务和文档状态
```

## Agent Answer

```mermaid
flowchart TD
    A[Question] --> B[Validate Input / Workspace]
    B --> C[Classify Intent]
    C -->|Knowledge| D[Knowledge Search Tool]
    C -->|Calculation| E[Deterministic Calculator Tool]
    C -->|Rule Check| F[Rule Evaluation Tool]
    C -->|General| G[Safe General Response]
    D --> H[Evidence Aggregation]
    E --> H
    F --> H
    G --> I[Safety / Citation Check]
    H --> I
    I --> J[Answer + Sources + Trace ID]
```

实际图会随着 Phase 1–4 的实现迭代，不能把尚未实现的节点描述成已完成能力。
