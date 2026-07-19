import cv2
import os
from ultralytics import YOLO


def main():
    # 1. 加载你的最强 AI 老兵
    model = YOLO(r"./runs/pose/train7/weights/best.pt")

    # 2. 你的游戏视频路径
    video_path = r"D:\Code\Python\ObjectDetection\videos\4.mp4"

    # 3. 设置 CVAT 专用的输出文件夹
    output_dir = r"D:\Code\Python\ObjectDetection\cvat_prep"
    images_dir = os.path.join(output_dir, "images")
    labels_dir = os.path.join(output_dir, "labels")
    os.makedirs(images_dir, exist_ok=True)
    os.makedirs(labels_dir, exist_ok=True)

    # 打开视频流
    cap = cv2.VideoCapture(video_path)
    fps = int(cap.get(cv2.CAP_PROP_FPS))

    frame_stride = fps // 2

    frame_idx = 0
    saved_count = 0

    print(f"🎬 正在读取视频，每 {frame_stride} 帧抽取并预标注一次...")

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break  # 视频读完了

        # 只处理抽中的帧
        if frame_idx % frame_stride == 0:
            base_name = f"frame_{frame_idx:06d}"
            img_path = os.path.join(images_dir, f"{base_name}.jpg")
            txt_path = os.path.join(labels_dir, f"{base_name}.txt")

            cv2.imwrite(img_path, frame)

            results = model.predict(source=frame, conf=0.4, verbose=False)

            with open(txt_path, 'w') as f:
                for result in results:
                    if len(result.boxes) == 0:
                        continue

                    boxes = result.boxes.xywhn
                    classes = result.boxes.cls
                    keypoints = result.keypoints.xyn

                    for i in range(len(boxes)):
                        cls_id = int(classes[i].item())
                        bx, by, bw, bh = boxes[i].tolist()
                        kpts = keypoints[i].tolist()

                        kpt_str = ""
                        for kp in kpts:
                            kx, ky = kp[0], kp[1]
                            vis = 2 if (kx > 0 or ky > 0) else 0
                            kpt_str += f"{kx:.6f} {ky:.6f} {vis} "

                        f.write(f"{cls_id} {bx:.6f} {by:.6f} {bw:.6f} {bh:.6f} {kpt_str.strip()}\n")

            saved_count += 1
            if saved_count % 10 == 0:
                print(f"已处理并预标注 {saved_count} 张图像...")

        frame_idx += 1

    cap.release()
    print(f"\n✅ 搞定！从长视频中共提取并标注了 {saved_count} 张高价值图片。")
    print(f"图片保存在: {images_dir}")
    print(f"标签保存在: {labels_dir}")


if __name__ == "__main__":
    main()