import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_json(filename):
    path = os.path.join(BASE_DIR, "config", filename)
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


settings = load_json("settings.json")
models_config = load_json("models.json")

MODEL_NAME = settings.get("model", "deepseek")
CURRENT_MODEL_CONFIG = models_config["models"].get(MODEL_NAME, models_config["models"]["deepseek"])

OBS_HOST = "localhost"
OBS_PORT = 4455
OBS_PASSWORD = "123456"

CHARACTER_NAME = settings.get("character_name", "小雪")
SYSTEM_PROMPT = settings.get("character_prompt", "")

TTS_ENABLED = settings.get("tts", True)
OBS_ENABLED = settings.get("obs", True)
LIVE2D_ENABLED = settings.get("live2d", False)
AUTO_REPLY = settings.get("auto_reply", True)
IDLE_TALK_INTERVAL = settings.get("idle_talk_interval", 60)


def get_model_config(model_name=None):
    if model_name is None:
        model_name = MODEL_NAME
    return models_config["models"].get(model_name)


def get_current_model_config():
    return CURRENT_MODEL_CONFIG


def switch_model(model_name):
    global MODEL_NAME, CURRENT_MODEL_CONFIG
    if model_name in models_config["models"]:
        MODEL_NAME = model_name
        CURRENT_MODEL_CONFIG = models_config["models"][model_name]
        return True
    return False


def get_all_models():
    return {
        name: {
            "name": cfg["name"],
            "description": cfg["description"]
        }
        for name, cfg in models_config["models"].items()
    }