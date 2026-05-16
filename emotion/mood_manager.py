current_mood = "happy"


def set_mood(mood):
    """设置当前情绪"""
    global current_mood
    current_mood = mood


def get_mood():
    """获取当前情绪"""
    return current_mood