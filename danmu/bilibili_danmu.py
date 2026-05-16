import asyncio
import blivedm

from ai.openai_client import ask_ai
from tts.tts_engine import speak
from obs.subtitle import update_subtitle

ROOM_ID = 123456


class MyHandler(blivedm.BaseHandler):

    async def _on_danmaku(self, client, message):

        user_name = message.uname
        danmu = message.msg

        print(f"\n[{user_name}]：{danmu}")

        reply = ask_ai(danmu)

        print(f"\n[AI]：{reply}")

        update_subtitle(reply)

        speak(reply)


async def start_bilibili():

    client = blivedm.BLiveClient(ROOM_ID)

    handler = MyHandler()

    client.set_handler(handler)

    client.start()

    try:
        await asyncio.sleep(999999)
    finally:
        await client.stop_and_close()


# asyncio.run(main())