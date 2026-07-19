import math

# 假设你的屏幕是 2K 并且全屏运行
SCREEN_WIDTH = 2560
SCREEN_HEIGHT = 1440
CENTER_X = SCREEN_WIDTH // 2
CENTER_Y = SCREEN_HEIGHT // 2

# 平滑系数 (0.01 到 1.0 之间)
# 1.0 = 瞬间锁死 (必封号)
# 0.2 = 丝滑拉枪，比较像高手的正常人类操作
SMOOTH_FACTOR = 0.2


def calculate_mouse_offset(results):
    best_target = None
    min_distance = float('inf')

    for result in results:
        boxes = result.boxes.xywh  # 取绝对尺寸坐标
        classes = result.boxes.cls  # 取类别
        keypoints = result.keypoints.xy  # 取关键点绝对坐标

        # 如果画面里没人，直接退出
        if len(boxes) == 0 or keypoints is None:
            continue

        for i in range(len(boxes)):
            cls_id = int(classes[i].item())

            # 过滤掉队友 (假设你的 data.yaml 里 0 是敌人，1 是队友)
            if cls_id != 0:
                continue

            # 提取头部坐标 (假设你标注的 6 个点里，第 0 个点是头部)
            head_x = keypoints[i][0][0].item()
            head_y = keypoints[i][0][1].item()

            # 如果头部被遮挡，YOLO 会输出 (0,0)，这种情况跳过
            if head_x == 0 and head_y == 0:
                continue

            # 2. 计算敌人头部到屏幕中心（准星）的直线距离
            distance = math.sqrt((head_x - CENTER_X) ** 2 + (head_y - CENTER_Y) ** 2)

            # 3. 筛选出离准星最近的那个敌人
            if distance < min_distance:
                min_distance = distance
                best_target = (head_x, head_y)

    # 4. 计算偏移量并加入平滑阻尼
    if best_target:
        target_x, target_y = best_target

        raw_dx = target_x - CENTER_X
        raw_dy = target_y - CENTER_Y

        smooth_dx = int(raw_dx * SMOOTH_FACTOR)
        smooth_dy = int(raw_dy * SMOOTH_FACTOR)

        return smooth_dx, smooth_dy
    else:
        return 0, 0  # 没找到合适的敌人，鼠标保持不动