import asyncio

from tts.tts_engine import speak

from config.config import IDLE_TALK_INTERVAL


async def idle_talk():
    """没人弹幕时AI主动说话"""
    while True:
        await asyncio.sleep(IDLE_TALK_INTERVAL)

        text = "怎么没人陪我聊天呀..."

        print(f"[主动聊天] {text}")

        speak(text)