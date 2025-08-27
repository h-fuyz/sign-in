# sign-in

使用 Python 实现的自动签到，并通过 GitHub Actions 定时运行。

## 配置 GitHub Secrets

在仓库的 Settings → Secrets and variables → Actions 中添加以下 Secrets：

- `SESSION`
- `ACW_TC`
- `CDN_SEC_TC`
- `ACW_SC_V2`
- `NEW_API_USER`（可选，默认 `65830`）

以上值来自浏览器登录 `https://anyrouter.top` 后的 Cookie（或接口请求头）。

## 手动触发与调试

- 在 Actions 里选择 `Daily Sign In` 工作流，点击 Run workflow 可手动触发。
- 可选择传入 `debug=true` 查看更详细的日志。

## 本地调试（可选）

1. 安装 Python 3.10+，并创建虚拟环境：

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
```

2. Dry Run（不会真正发请求，仅打印将要发送的头与 Cookie 键）：

```bash
DRY_RUN=1 DEBUG=1 python scripts/sign_in.py
```

3. 真正请求（需要设置环境变量）：

```bash
export SESSION=xxxx
export ACW_TC=xxxx
export CDN_SEC_TC=xxxx
export ACW_SC_V2=xxxx
export NEW_API_USER=65830
python scripts/sign_in.py
```

## 工作流说明

工作流文件位于 `.github/workflows/sign-in.yml`，会：

- 使用 actions/setup-python 安装 Python
- 安装 `requirements.txt` 依赖
- 读取 Secrets 注入为环境变量
- 运行 `python scripts/sign_in.py`
