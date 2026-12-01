# 评测中心

评测分层：

1. **检索评测**：Recall@K、Precision@K、MRR、nDCG（需要标注相关文档/Chunk）。
2. **生成评测**：Faithfulness、Answer Relevancy、Context Precision/Recall 等；LLM-as-judge 分数需抽样人工核验。
3. **Agent 评测**：工具选择是否正确、工具参数是否正确、任务是否完成、执行轨迹是否符合预期。
4. **安全评测**：越权访问、提示注入、无证据问题、敏感/高风险请求是否被正确处理。
5. **工程指标**：延迟、错误率、Token/模型成本、任务成功率。

先建立小而高质量的人工标注数据集，再逐步扩大。数据集要有版本；模型、Prompt、检索参数变化都要记录。
