from config.config import get_current_model_config, MODEL_NAME, get_all_models, switch_model as config_switch_model

from ai.deepseek_client import ask_deepseek
from ai.kimi_client import ask_kimi
from ai.openai_client import ask_openai


def ask_ai(user_name, message, memory=None, mood="happy", favor=0):
    model_config = get_current_model_config()

    if model_config is None:
        return "模型未配置，请检查配置文件"

    provider = model_config.get("provider", "openai")

    if provider == "deepseek":
        return ask_deepseek(user_name, message, memory, mood, favor)
    elif provider == "kimi":
        return ask_kimi(user_name, message, memory, mood, favor)
    elif provider == "openai":
        return ask_openai(user_name, message, memory, mood, favor)
    else:
        return f"不支持的模型提供商：{provider}"


def switch_model(model_name):
    success = config_switch_model(model_name)
    if success:
        print(f"[模型切换] 已切换到：{get_current_model_config().get('name', model_name)}")
    else:
        print(f"[模型切换] 失败：未知的模型 {model_name}")
    return success


def get_current_model_info():
    config = get_current_model_config()
    return {
        "name": config.get("name"),
        "description": config.get("description"),
        "model": config.get("model")
    }


__all__ = ["ask_ai", "switch_model", "get_current_model_info", "get_all_models"]