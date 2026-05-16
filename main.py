import asyncio

from core.queue_manager import danmu_queue

from core.ai_worker import ai_worker
from core.tts_worker import tts_worker

from automation.idle_talk import idle_talk


async def main():

    print("=" * 50)
    print("   AI虚拟女友小雪 启动成功！")
    print("=" * 50)
    print("  输入消息与小雪聊天，输入 q 退出")
    print("=" * 50)

    asyncio.create_task(ai_worker())

    asyncio.create_task(tts_worker())

    asyncio.create_task(idle_talk())

    loop = asyncio.get_event_loop()

    while True:
        try:
            user_input = await loop.run_in_executor(None, input, "\n[你]：")

            if user_input.lower() == 'q':
                print("再见！小雪会想你的～")
                break

            if user_input.strip():
                user_name = "用户"
                await danmu_queue.put((user_name, user_input))
            else:
                print("[提示] 请输入内容后再发送")

        except EOFError:
            break
        except KeyboardInterrupt:
            print("\n再见！小雪会想你的～")
            break


if __name__ == "__main__":

    asyncio.run(main())