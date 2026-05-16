from core.queue_manager import tts_queue

from tts.tts_engine import speak


async def tts_worker():

    while True:

        text = await tts_queue.get()

        try:

            success = speak(text, timeout=10)

            if not success:
                print(f"[TTS] 播放失败或超时，跳过文本：{text[:20]}...")

        except Exception as e:

            print("TTS错误：", e)