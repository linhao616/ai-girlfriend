import random

messages = [
    "小雪你在干嘛呀？",
    "今天心情怎么样？",
    "想我了没？",
    "陪我聊聊天呗",
    "小雪最可爱了！"
]


def get_fake_danmu():
    return random.choice(messages)