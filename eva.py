import kmNet
import cv2
import numpy as np
import mss
import torch
from ultralytics import YOLO
import logging
import time
import random

# ================= 核心配置区 =================
BOX_IP = '192.168.2.188'
BOX_PORT = '16481'
BOX_UUID = '50E33CAB'

SCREEN_WIDTH, SCREEN_HEIGHT = 2560, 1440
ROI_SIZE = 1024

AIM_SPEED = 70
CONF_THRESH = 0.6
SMOOTH_FACTOR = 0.3

sct_area = {
    "top": int((SCREEN_HEIGHT // 2) - (ROI_SIZE // 2)),
    "left": int((SCREEN_WIDTH // 2) - (ROI_SIZE // 2)),
    "width": ROI_SIZE,
    "height": ROI_SIZE
}
ROI_CENTER = ROI_SIZE // 2

# ================= 日志系统配置 =================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger("AI_Vision")


# ==========================================

def init_hardware():
    logger.info(f"📡 正在握手物理硬件 {BOX_IP}...")
    ret = kmNet.init(BOX_IP, BOX_PORT, BOX_UUID)
    if ret == 0:
        logger.info("✅ 硬件链路已打通！BattlEye 扫描已规避。")
        kmNet.monitor(8888)  # 开启物理按键广播监听
        logger.info("🎧 物理键鼠监听端口 8888 已开启。")
        return True
    else:
        logger.error(f"❌ 初始化失败，错误码：{ret}")
        return False


def main():
    if not init_hardware(): return

    device = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")
    logger.info(f"🚀 AI 引擎启动，挂载设备: {device}")

    model = YOLO(r"./runs/pose/train10/weights/best.pt").to(device)
    sct = mss.mss()

    logger.info("🎯 系统已就绪。进入低功耗待命模式...")
    logger.info("💡 操作指南：按住 [鼠标右键] 激活 AI 算力与锁头！")

    # 状态记录变量（用于防抖，防止日志狂刷）
    was_aiming = False
    last_log_time = time.time()

    while True:
        # 1. 抓图 (保证 Debug 窗口实时性)
        sct_img = sct.grab(sct_area)
        frame = np.array(sct_img)
        frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)

        # 2. 物理按键监控 (通过 8888 端口获取 GPW2 的真实状态)
        is_aiming = kmNet.isdown_right() == 1

        # 记录状态切换日志
        if is_aiming and not was_aiming:
            logger.info("🔫 [右键按下] AI 算力全开，正在搜索目标...")
        elif not is_aiming and was_aiming:
            logger.info("⏸️ [右键松开] AI 进入休眠，停止干预。")
        was_aiming = is_aiming

        if is_aiming:
            # 3. AI 推理 (仅在按下右键时消耗 GPU 算力)
            results = model.predict(source=frame, conf=CONF_THRESH, imgsz=ROI_SIZE, verbose=False)

            best_target = None
            min_dist = float('inf')

            for r in results:
                if r.keypoints is not None:
                    kps = r.keypoints.xy.cpu().numpy()
                    for person_kps in kps:
                        if len(person_kps) > 0:
                            head_x, head_y = person_kps[0]
                            if head_x == 0 and head_y == 0: continue

                            dx = int(head_x - ROI_CENTER)
                            dy = int(head_y - ROI_CENTER)
                            dist = np.sqrt(dx ** 2 + dy ** 2)

                            if dist < min_dist:
                                min_dist = dist
                                best_target = (dx, dy)

            # 4. 移动执行
            if best_target:
                tx, ty = best_target

                # 基础平滑处理
                move_x = int(tx * SMOOTH_FACTOR)
                move_y = int(ty * SMOOTH_FACTOR)

                if abs(move_x) > 1 or abs(move_y) > 1:
                    # ================= 核心：贝塞尔曲线生成器 =================
                    # 我们不走直线了！我们在起点和终点之间，随机生成两个“控制力场（控制点）”
                    # 让鼠标像人类手腕发力一样，画一条带有随机微小弧度的线过去

                    # 随机偏移量 (控制曲线的弯曲程度，拉枪越远，弯曲可控范围越大)
                    # 偏移幅度大概是总移动距离的 10% 到 20%
                    offset_range_x = max(2, int(abs(move_x) * 0.15))
                    offset_range_y = max(2, int(abs(move_y) * 0.15))

                    # 控制点 1：大概在路程的 1/3 处，加上随机抖动
                    p1_x = int(move_x * 0.33) + random.randint(-offset_range_x, offset_range_x)
                    p1_y = int(move_y * 0.33) + random.randint(-offset_range_y, offset_range_y)

                    # 控制点 2：大概在路程的 2/3 处，加上随机抖动
                    p2_x = int(move_x * 0.66) + random.randint(-offset_range_x, offset_range_x)
                    p2_y = int(move_y * 0.66) + random.randint(-offset_range_y, offset_range_y)

                    # 使用 kmNet.move_beizer 发送硬件级曲线指令
                    kmNet.move_beizer(move_x, move_y, AIM_SPEED, p1_x, p1_y, p2_x, p2_y)
                    # ==========================================================
                    current_time = time.time()
                    if current_time - last_log_time > 0.5:
                        logger.info(f"🎯 击发！发送贝塞尔偏移: X={move_x}, Y={move_y}")
                        last_log_time = current_time

            # 调试显示：画出检测框和骨骼
            frame = results[0].plot()

        # 5. 窗口渲染 (画个绿色的中心十字)
        cv2.crosshair = cv2.line(frame, (ROI_CENTER - 15, ROI_CENTER), (ROI_CENTER + 15, ROI_CENTER), (0, 255, 0), 2)
        cv2.crosshair = cv2.line(frame, (ROI_CENTER, ROI_CENTER - 15), (ROI_CENTER, ROI_CENTER + 15), (0, 255, 0), 2)

        status_text = "AI ACTIVE (AIMING)" if is_aiming else "STANDBY (HOLD RIGHT MOUSE)"
        color = (0, 255, 0) if is_aiming else (0, 0, 255)
        cv2.putText(frame, status_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

        # cv2.imshow("Agent", frame)
        #
        # if cv2.waitKey(1) & 0xFF == ord('h'):
        #     logger.info("🛑 收到退出指令，安全关闭进程。")
        #     break

    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()