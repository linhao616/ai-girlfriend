from core.queue_manager import danmu_queue
import asyncio
import json
import struct
import zlib

import aiohttp
import websockets

from ai.openai_client import ask_ai
from obs.subtitle import update_subtitle
from tts.tts_engine import speak

# 直播间id
ROOM_ID = 123456


async def get_room_real_id(room_id):

    url = (
        f"https://api.live.bilibili.com/room/v1/Room/room_init?id={room_id}"
    )

    async with aiohttp.ClientSession() as session:

        async with session.get(url) as resp:

            data = await resp.json()

            return data["data"]["room_id"]


def make_packet(data, op=7):

    body = json.dumps(data).encode("utf-8")

    header = struct.pack(
        ">IHHII",
        16 + len(body),
        16,
        1,
        op,
        1
    )

    return header + body


async def heartbeat(ws):

    while True:

        packet = struct.pack(">IHHII", 16, 16, 1, 2, 1)

        await ws.send(packet)

        await asyncio.sleep(30)


async def handle_message(raw_data):

    packet_len = struct.unpack(">I", raw_data[:4])[0]

    ver = struct.unpack(">H", raw_data[6:8])[0]

    op = struct.unpack(">I", raw_data[8:12])[0]

    body = raw_data[16:packet_len]

    if ver == 2:
        body = zlib.decompress(body)

        offset = 0

        while offset < len(body):

            sub_len = struct.unpack(">I", body[offset:offset+4])[0]

            await handle_message(body[offset:offset+sub_len])

            offset += sub_len

        return

    if op == 5:

        try:
            msg = json.loads(body.decode("utf-8"))

            cmd = msg.get("cmd", "")

            if "DANMU_MSG" in cmd:

                user_name = msg["info"][2][1]

                danmu = msg["info"][1]

                print(f"\n[{user_name}]：{danmu}")

                # reply = ask_ai(danmu)
                await danmu_queue.put((user_name, danmu))

                print(f"\n[AI]：{reply}")

                update_subtitle(reply)

                speak(reply)

        except Exception as e:

            print("消息解析失败：", e)


async def start_bilibili_ws():

    real_room_id = await get_room_real_id(ROOM_ID)

    print(f"真实房间号：{real_room_id}")

    uri = "wss://broadcastlv.chat.bilibili.com/sub"

    async with websockets.connect(uri) as ws:

        auth_data = {
            "uid": 0,
            "roomid": real_room_id,
            "protover": 2,
            "platform": "web",
            "type": 2
        }

        await ws.send(make_packet(auth_data))

        print("已连接 B站弹幕服务器")

        asyncio.create_task(heartbeat(ws))

        while True:

            data = await ws.recv()

            await handle_message(data)