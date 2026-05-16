from core.queue_manager import danmu_queue, tts_queue

from ai.model_manager import ask_ai
from obs.subtitle import update_subtitle

from memory.user_memory import get_memory
from emotion.mood_manager import get_mood
from relationship.favorability import get_favor


async def ai_worker():

    while True:

        user_name, danmu = await danmu_queue.get()

        print(f"\n[{user_name}]：{danmu}")

        try:
            memory = get_memory(user_name)
            mood = get_mood()
            favor = get_favor(user_name)

            reply = ask_ai(user_name, danmu, memory, mood, favor)

            print(f"\n[AI]：{reply}")

            update_subtitle(reply)

            await tts_queue.put(reply)

        except Exception as e:

            print("AI错误：", e)