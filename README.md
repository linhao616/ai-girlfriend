# 🤖 AI虚拟女友小雪

一个基于多AI模型的虚拟主播/虚拟女友系统，支持实时对话、记忆系统、情绪管理、TTS语音合成和OBS字幕。

## ✨ 功能特性

### 🎭 AI核心
- **多模型支持**: DeepSeek / Kimi / OpenAI GPT / 通义千问
- **记忆系统**: 记住用户说过的话，实现长期陪伴
- **情绪系统**: AI拥有情绪状态
- **好感度系统**: 与用户关系逐渐成长

### 🎤 语音合成
- **TTS语音**: 支持语音播报AI回复
- **超时保护**: 防止TTS卡住导致程序阻塞
- **异步处理**: 不影响主程序运行

### 📺 OBS集成
- **实时字幕**: 自动更新OBS字幕源
- **弹幕显示**: 观众弹幕实时显示

### 💬 交互模式
- **用户输入模式**: 直接输入消息与AI聊天
- **主动聊天**: 长时间无互动时AI会主动说话
- **B站弹幕模式**: 支持连接B站直播间接收真实弹幕

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置API Key

编辑 `.env` 文件，填入您的API Key：

```env
DEEPSEEK_API_KEY=your_key_here
```

### 3. 启动程序

```bash
# Windows一键启动
start.bat

# 或手动运行
python main.py
```

### 4. 开始聊天

```
==================================================
   AI虚拟女友小雪 启动成功！
==================================================
  输入消息与小雪聊天，输入 q 退出
==================================================

[你]：小雪，你今天心情怎么样？

[用户]：小雪，你今天心情怎么样？
[AI]：宝宝～我今天心情很好呀，因为有你在陪我聊天呢～
```

## 📁 项目结构

```
ai-girlfriend/
├── main.py                 # 主入口
├── start.bat              # Windows启动脚本
├── requirements.txt       # 依赖列表
├── .env                   # API Key配置
│
├── config/
│   ├── config.py         # 配置管理器
│   ├── settings.json    # 应用设置
│   └── models.json      # AI模型配置
│
├── ai/                   # AI核心模块
│   ├── model_manager.py # 模型管理器（统一接口）
│   ├── prompt.py        # 提示词管理
│   ├── deepseek_client.py
│   ├── kimi_client.py
│   └── openai_client.py
│
├── memory/              # 记忆系统
├── emotion/             # 情绪系统
├── relationship/        # 好感度系统
├── danmu/              # 弹幕系统
├── tts/                # TTS语音系统
├── obs/                # OBS字幕系统
├── automation/         # 自动化系统
└── core/               # 核心工作器
```

## ⚙️ 配置说明

### 切换AI模型

编辑 `config/settings.json`：

```json
{
    "model": "deepseek",
    "character_name": "小雪"
}
```

支持的模型：
| 模型 | 特点 | 配置名 |
|------|------|--------|
| DeepSeek | 修仙对话强 | `deepseek` |
| Kimi | 长文本处理 | `kimi` |
| OpenAI | 情商高 | `openai` |
| 通义千问 | 阿里云 | `qwen` |

### 模型参数

编辑 `config/models.json` 自定义模型参数：

```json
{
    "models": {
        "deepseek": {
            "temperature": 0.8,
            "max_tokens": 2000
        }
    }
}
```

## 🔧 API Key申请

| 模型 | 申请地址 |
|------|----------|
| DeepSeek | https://platform.deepseek.com/ |
| Kimi | https://platform.moonshot.cn/ |
| OpenAI | https://platform.openai.com/ |
| 通义千问 | https://dashscope.aliyun.com/ |

## 📦 打包发布

### PyInstaller打包

```bash
pyinstaller ^
    -F ^
    main.py ^
    --add-data ".env;." ^
    --add-data "config;config"
```

### 发布目录结构

```
dist/
├── main.exe
├── .env              # 用户可自行修改
└── config/          # 配置文件
```

## 🛠️ 开发指南

### 添加新的AI模型

1. 在 `config/models.json` 中添加模型配置
2. 创建新的 `ai/xxx_client.py` 文件
3. 在 `ai/model_manager.py` 中注册模型

示例：

```python
# ai/xxx_client.py
def ask_xxx(user_name, message, memory=None, mood="happy", favor=0):
    # 实现模型调用逻辑
    return response
```

```python
# ai/model_manager.py
from ai.xxx_client import ask_xxx

def ask_ai(...):
    if provider == "xxx":
        return ask_xxx(...)
```

## 🎨 后续规划

- [ ] Live2D角色联动
- [ ] 语音情绪切换
- [ ] 后台管理面板
- [ ] 多角色系统
- [ ] 插件系统
- [ ] 自动直播功能
- [ ] LangChain集成
- [ ] RAG知识库

## 📄 License

MIT License

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📧 联系方式

如有问题，请通过 GitHub Issues 联系。