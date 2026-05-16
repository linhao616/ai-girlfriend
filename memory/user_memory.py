user_memory = {}


def save_memory(user, text):
    """保存用户的记忆"""
    if user not in user_memory:
        user_memory[user] = []
    user_memory[user].append(text)


def get_memory(user):
    """获取用户的记忆"""
    return user_memory.get(user, [])