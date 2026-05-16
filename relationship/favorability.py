favorability = {}


def add_favor(user, value):
    """增加用户好感度"""
    if user not in favorability:
        favorability[user] = 0
    favorability[user] += value


def get_favor(user):
    """获取用户好感度"""
    return favorability.get(user, 0)