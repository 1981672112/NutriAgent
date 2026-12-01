# ADR-0002：初始技术栈

- 状态：Accepted（后续可根据实测调整）
- 日期：2026-11-27

## 决策

- Python 3.12 + uv
- FastAPI + Pydantic v2
- LangChain（模型/Embedding/检索集成）
- LangGraph（显式 Agent 工作流）
- PostgreSQL + pgvector（关系数据与向量）
- Redis + Celery（后续阶段的异步任务）
- Docling + 格式专用解析器
- Streamlit（第一版演示 UI）
- Pytest + Ruff
- Ragas + 自定义指标 + Langfuse（后续阶段）

## 原因

优先控制组件数量，先完成单库、单 Agent、单知识库的可运行闭环，再按业务需要增加组件。

## 不选择的做法

第一版不同时维护 Chroma、FAISS、Qdrant、Milvus 多种向量库；不先构建多 Agent；不同时运行 MySQL 和 PostgreSQL 主业务库。
