# 本地开发环境

## 基线

- Windows 11
- Python 3.12.x（本项目当前基线）
- uv
- Git
- Ollama（本地模型服务，后续接入）
- Docker Desktop（到数据库/Redis阶段再安装和配置）

## 初始化（Phase 0 将逐步执行）

```powershell
uv python install 3.12
uv sync --dev
git init
git add .
git commit -m "chore: initialize NutriAgent project"
```

`.env.example` 是配置模板。复制为 `.env` 后填写自己的本地值；`.env` 已加入 `.gitignore`。

## 开发约定

- 使用 `src/` layout。
- 先写最小可验证功能，再抽象公共接口。
- 每个核心模块至少有单元测试。
- API Schema、数据库模型、领域模型不要混为一谈。
- 不在业务逻辑中硬编码模型密钥、数据库地址和模型名。
- 不把真实个人健康数据上传到 GitHub。
