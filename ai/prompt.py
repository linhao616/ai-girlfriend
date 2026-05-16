from config.config import SYSTEM_PROMPT, CHARACTER_NAME


def build_system_prompt():
    return SYSTEM_PROMPT


def build_context_prompt(user_name, memory, mood, favor):
    context = []

    memory_prompt = f"关于{user_name}的记忆：{memory}" if memory else f"还没有关于{user_name}的记忆"
    context.append({
        "role": "system",
        "content": memory_prompt
    })

    context.append({
        "role": "system",
        "content": f"当前情绪：{mood}"
    })

    context.append({
        "role": "system",
        "content": f"当前好感度：{favor}"
    })

    return context


def build_messages(user_name, message, memory=None, mood="happy", favor=0):
    messages = [
        {
            "role": "system",
            "content": build_system_prompt()
        }
    ]

    if memory is not None or mood or favor:
        messages.extend(build_context_prompt(user_name, memory, mood, favor))

    messages.append({
        "role": "user",
        "content": message
    })

    return messages