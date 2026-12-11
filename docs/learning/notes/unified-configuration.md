# Feature 01：统一配置管理

## 目标与原理

配置管理把应用运行所需的参数集中定义、读取和校验，避免在业务代码中散落环境变量读取逻辑。NutriAgent 使用 `pydantic-settings` 的 `BaseSettings` 定义配置模型：创建 `Settings` 实例时，读取环境变量和项目工作目录下的 `.env` 文件，并在实例化阶段完成类型转换和校验。

配置来源的优先级可概括为：显式构造参数 > 操作系统环境变量 > `.env` 文件 > 字段默认值。`SettingsConfigDict` 统一声明 `.env` 文件路径、编码、大小写策略和额外字段处理方式。

`get_settings()` 使用 `functools.lru_cache(maxsize=1)` 缓存进程内的配置实例。模块导入时只定义类和函数，不创建 `Settings` 实例，因此不会在导入模块时读取配置文件或发起网络请求。

## 配置字段

| 字段 | 类型 | 默认值 / 约束 | 用途 |
|---|---|---|---|
| `APP_NAME` | `str` | `NutriAgent AI` | 应用名称 |
| `APP_ENV` | `Literal` | `development`；仅允许 `development`、`test`、`production` | 运行环境 |
| `LOG_LEVEL` | `str` | `INFO` | 日志级别配置值；本 Feature 不实现日志系统 |
| `DATABASE_URL` | `SecretStr` | 本地开发 PostgreSQL URL | 数据库连接字符串 |
| `REDIS_URL` | `SecretStr` | 本地 Redis URL | Redis 连接字符串 |
| `OLLAMA_BASE_URL` | `str` | `http://127.0.0.1:11434` | Ollama 服务地址 |
| `CHAT_MODEL` | `str` | `qwen3.5:4b` | 对话模型名称 |
| `EMBEDDING_MODEL` | `str` | `bge-m3:latest` | Embedding 模型名称 |
| `EMBEDDING_DIMENSIONS` | `int` | `1024`，必须大于 0 | 向量维度 |
| `LANGFUSE_PUBLIC_KEY` | `str \| None` | `None` | Langfuse 公钥 |
| `LANGFUSE_SECRET_KEY` | `SecretStr \| None` | `None` | Langfuse 密钥 |
| `LANGFUSE_HOST` | `str` | `http://localhost:3000` | Langfuse 服务地址 |

数据库 URL、Redis URL 和 Langfuse Secret Key 使用 `SecretStr`，普通 `str()`、模型 `repr()` 等展示会遮蔽值。只有确实需要建立连接的代码才应显式调用 `get_secret_value()`；不要将其写入日志。

## 输入、输出与使用方式

- 输入：操作系统环境变量、项目根目录 `.env`，或实例化 `Settings(...)` 时传入的显式参数。
- 输出：经过验证的 `Settings` 对象；字符串数字会转换为整数，非法环境值或非正向量维度会抛出 Pydantic `ValidationError`。
- 配置模板：复制仓库根目录 `.env.example` 为 `.env`，再按本机环境修改。不要提交真实 `.env`。

```python
from nutriagent.core.config import get_settings

settings = get_settings()
print(settings.APP_ENV)
print(settings.EMBEDDING_DIMENSIONS)

# 只有确实需要连接数据库时才显式取得明文连接字符串：
database_url = settings.DATABASE_URL.get_secret_value()
```

`get_settings()` 第一次调用时读取配置并缓存；后续调用返回同一个对象。测试或确实需要重新加载配置时使用 `get_settings.cache_clear()`。由于 `.env` 使用相对路径，默认从进程当前工作目录查找；启动应用时应从项目根目录运行。

## 边界

本 Feature 只负责配置定义、加载、类型校验和缓存，不创建数据库连接、Redis 客户端、Ollama 客户端、Langfuse 客户端或日志系统。配置值存在并不表示对应外部服务可用。
