import pyttsx3
import threading
import time

engine = pyttsx3.init()

engine.setProperty('rate', 180)
engine.setProperty('volume', 1)

is_speaking = False
_speak_lock = threading.Lock()


def speak(text, timeout=10):
    """TTS播放函数，带超时检测"""
    global is_speaking

    print(f"[TTS] {text}")

    with _speak_lock:
        if is_speaking:
            print("[TTS] 跳过：上一个播放尚未完成")
            return False

        is_speaking = True

    def _speak():
        try:
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print(f"[TTS] 播放错误：{e}")
        finally:
            global is_speaking
            is_speaking = False

    thread = threading.Thread(target=_speak, daemon=True)
    thread.start()

    thread.join(timeout=timeout)

    if thread.is_alive():
        print(f"[TTS] 超时（{timeout}秒），跳过当前播放")
        return False

    return True