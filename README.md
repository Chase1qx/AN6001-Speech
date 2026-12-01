# AI Voice Assistant with Groq

A small Gradio web application for the Week 4 speech-recognition workflow.
The browser captures speech, Groq generates a concise answer, and the browser
reads that answer aloud.

## Workflow

```text
Browser speech recognition
        ↓
Recognized text
        ↓
Groq chat completion
        ↓
Browser speech synthesis
```

The microphone is accessed through the browser's Web Speech API. Speech is
not recorded by the Python server. The recognized text is sent to the Groq API
to generate an answer.

## Files

| File | Purpose |
|---|---|
| `app.py` | Gradio interface and Groq request logic |
| `requirements.txt` | Python dependencies used by Render |
| `README.md` | Setup, deployment, usage, and troubleshooting notes |

## Local Setup

Python 3.10 or newer is recommended.

### Windows PowerShell

```powershell
cd "C:\path\to\render\render"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
$env:GROQ_API_KEY = "your_groq_api_key"
python app.py
```

### macOS or Linux

```bash
cd /path/to/render/render
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
export GROQ_API_KEY="your_groq_api_key"
python app.py
```

Open `http://localhost:7860` in Chrome or Microsoft Edge.

## Environment Variables

| Variable | Required | Default | Purpose |
|---|---:|---|---|
| `GROQ_API_KEY` | Yes | None | Authenticates requests to Groq |
| `GROQ_MODEL` | No | `openai/gpt-oss-20b` | Overrides the Groq model |
| `PORT` | Render only | `7860` | Port assigned by the hosting platform |

Create a Groq API key in the Groq console. Never put the real key in `app.py`,
`README.md`, a notebook, or a Git commit.

## Deploy to Render

1. Upload the contents of this folder to a GitHub repository.
2. In Render, create a **Web Service** and connect the repository.
3. Select **Python 3** as the runtime.
4. Use the following settings:

   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python app.py`

5. Add `GROQ_API_KEY` under the service's environment variables. Add
   `GROQ_MODEL` only if you need a different model.
6. Deploy the service and open the public HTTPS URL in Chrome or Edge.

Render supplies the `PORT` environment variable automatically. `app.py` binds
to `0.0.0.0` so the service is reachable from Render.

## How to Use

1. Open the deployed HTTPS URL in Chrome or Microsoft Edge.
2. Allow microphone access when the browser asks.
3. Click **Start Speaking** and ask a short question.
4. Review or edit the text in **Recognized Text**.
5. Click **Ask Groq** if you prefer to submit edited or typed text.
6. Click **Replay Answer** if the browser blocks automatic playback.
7. Click **Clear** to remove the text and stop speech playback.

Microphone access normally requires `localhost` or HTTPS. A public Render URL
provides HTTPS.

## Troubleshooting

| Problem | Suggested action |
|---|---|
| Microphone button does nothing | Use Chrome or Edge and allow microphone permission |
| Speech recognition is unavailable | Type the question and click **Ask Groq** |
| Browser does not speak the answer | Check the device volume, then click **Replay Answer** |
| `GROQ_API_KEY is not configured` | Add the key to the environment and restart or redeploy |
| Groq authentication error | Replace the key and confirm it is active |
| Groq model error | Check that the selected model is available for the account |
| Rate-limit or quota error | Wait, raise the quota, or use a different model |
| Render service fails to start | Check the build logs and confirm `PORT` is not hardcoded |

## Security and Privacy

- API keys are read from environment variables and are never stored in source
  code.
- Recognized text is sent to Groq to generate an answer.
- Browser speech recognition may use an online service provided by the browser
  vendor.
- Do not submit passwords, personal data, confidential business information, or
  other sensitive content.
- A public deployment can consume the Groq account's quota. Restrict access or
  add authentication before sharing a service widely.

## Limitations

This project is an educational prototype. Browser speech recognition support,
Groq model availability, API limits, and response quality can change. The
system prompt instructs the model to answer briefly in plain language suitable
for speech, but generated answers still require human judgment.

---

# Groq AI 语音助手

这是一个用于 Week 4 语音识别流程的 Gradio 网页应用。浏览器负责采集语音，
Groq 生成简洁回答，随后由浏览器将回答朗读出来。

## 工作流程

```text
浏览器语音识别
        ↓
识别文本
        ↓
Groq 对话模型生成回答
        ↓
浏览器语音合成朗读
```

麦克风通过浏览器的 Web Speech API 访问，Python 服务器不会直接保存录音。
识别后的文本会发送到 Groq API 以生成回答。

## 文件说明

| 文件 | 用途 |
|---|---|
| `app.py` | Gradio 界面与 Groq 请求逻辑 |
| `requirements.txt` | Render 安装的 Python 依赖 |
| `README.md` | 安装、部署、使用和故障排查说明 |

## 本地运行

建议使用 Python 3.10 或更高版本。

### Windows PowerShell

```powershell
cd "C:\path\to\render\render"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
$env:GROQ_API_KEY = "your_groq_api_key"
python app.py
```

### macOS 或 Linux

```bash
cd /path/to/render/render
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
export GROQ_API_KEY="your_groq_api_key"
python app.py
```

在 Chrome 或 Microsoft Edge 中打开 `http://localhost:7860`。

## 环境变量

| 变量 | 是否必需 | 默认值 | 用途 |
|---|---:|---|---|
| `GROQ_API_KEY` | 是 | 无 | 用于验证 Groq 请求 |
| `GROQ_MODEL` | 否 | `openai/gpt-oss-20b` | 覆盖默认 Groq 模型 |
| `PORT` | 仅 Render | `7860` | 托管平台分配的端口 |

请在 Groq 控制台创建 API Key。不要把真实密钥写入 `app.py`、`README.md`、
Notebook 或任何 Git 提交。

## 部署到 Render

1. 将当前文件夹中的内容上传到 GitHub 仓库。
2. 在 Render 中创建一个 **Web Service**，并连接该仓库。
3. 运行时选择 **Python 3**。
4. 使用以下配置：

   - **Build Command：** `pip install -r requirements.txt`
   - **Start Command：** `python app.py`

5. 在服务的环境变量中添加 `GROQ_API_KEY`。只有需要更换模型时才添加
   `GROQ_MODEL`。
6. 完成部署后，在 Chrome 或 Microsoft Edge 中打开公开的 HTTPS URL。

Render 会自动提供 `PORT` 环境变量。`app.py` 绑定到 `0.0.0.0`，因此可以由
Render 从外部访问。

## 使用方法

1. 在 Chrome 或 Microsoft Edge 中打开部署后的 HTTPS URL。
2. 浏览器询问时，允许访问麦克风。
3. 点击 **Start Speaking**，说出一个简短问题。
4. 在 **Recognized Text** 中检查或修改识别结果。
5. 如需提交修改后的文本，点击 **Ask Groq**。
6. 如果浏览器阻止自动朗读，点击 **Replay Answer**。
7. 点击 **Clear** 清空文本并停止朗读。

麦克风访问通常要求使用 `localhost` 或 HTTPS。Render 提供的公开地址采用
HTTPS，因此满足该要求。

## 故障排查

| 问题 | 建议操作 |
|---|---|
| 点击麦克风按钮没有反应 | 使用 Chrome 或 Edge，并允许麦克风权限 |
| 浏览器不支持语音识别 | 直接输入问题并点击 **Ask Groq** |
| 浏览器没有朗读回答 | 检查设备音量，然后点击 **Replay Answer** |
| 提示 `GROQ_API_KEY is not configured` | 在环境中添加密钥并重启或重新部署 |
| Groq 身份验证失败 | 更换有效密钥并确认其状态 |
| Groq 模型错误 | 确认当前账户可以使用该模型 |
| 请求频率或额度受限 | 稍后重试、提高额度或更换模型 |
| Render 服务无法启动 | 查看构建日志，并确认没有硬编码 `PORT` |

## 安全与隐私

- API Key 只从环境变量读取，不会保存在源代码中。
- 识别后的文本会发送给 Groq 以生成回答。
- 浏览器的语音识别功能可能调用浏览器厂商提供的在线服务。
- 请勿提交密码、个人资料、企业机密或其他敏感内容。
- 公开部署可能消耗 Groq 账户额度。大规模分享前应限制访问或增加身份验证。

## 使用限制

本项目是教学原型。浏览器语音识别支持范围、Groq 模型可用性、API 限额和回答
质量都可能发生变化。系统提示词会要求模型使用适合朗读的简短纯文本回答，但
生成内容仍需要人工判断。
