import ctypes
import time
import os


class GHUBMouse:
    def __init__(self, dll_path="./ghub_device.dll"):
        # 加载 DLL
        self.gm = ctypes.CDLL(os.path.abspath(dll_path))
        self.gm.device_open.restype = ctypes.c_bool
        self.gm.moveR.argtypes = [ctypes.c_int, ctypes.c_int]

        success = self.gm.device_open()
        if success:
            print("✅ 成功连接到 G HUB 底层驱动！")

    def move(self, dx, dy):
        self.gm.moveR(int(dx), int(dy))

    def close(self):
        self.gm.device_close()


if __name__ == "__main__":
    mouse = GHUBMouse()
    print("3秒后测试鼠标向右下角滑动...")
    time.sleep(3)
    for _ in range(20):
        mouse.move(10, 10)
        time.sleep(0.01)
    mouse.close()