import os
import shutil


def main():
    # ================= 配置区 =================
    # 1. 你刚从 CVAT 下载解压出来的新数据路径（请修改为你实际的路径）
    target_images_dir = r"D:\Code\Python\ObjectDetection\marathon_samples\cvat_export\images"
    target_labels_dir = r"D:\Code\Python\ObjectDetection\marathon_samples\cvat_export\labels"

    # 2. 你的 YOLO 主数据集路径 (不动)
    new_images_dir = r"D:\Code\Python\ObjectDetection\marathon_pre_dataset\11\images\train"
    new_labels_dir = r"D:\Code\Python\ObjectDetection\marathon_pre_dataset\11\labels\train"

    # 3. 给这批新数据起个前缀名！比如这是第二局游戏，就叫 "game2_"
    # 加上前缀后，frame_000000.jpg 就会变成 game2_frame_000000.jpg，绝不会重名！
    prefix = "game4_"
    # ==========================================

    os.makedirs(target_images_dir, exist_ok=True)
    os.makedirs(target_labels_dir, exist_ok=True)

    success_count = 0

    print(f"🚀 开始合并数据，添加前缀: '{prefix}'")

    # 遍历新下载的图片
    for img_name in os.listdir(new_images_dir):
        if not img_name.lower().endswith(('.png', '.jpg', '.jpeg')):
            continue

        # 找到对应的 txt 文件名
        base_name = os.path.splitext(img_name)[0]
        txt_name = base_name + ".txt"

        # 源文件完整路径
        src_img = os.path.join(new_images_dir, img_name)
        src_txt = os.path.join(new_labels_dir, txt_name)

        # 如果这张图片有对应的标签文件，我们就开始搬运
        if os.path.exists(src_txt):
            # 拼接带前缀的新名字
            new_img_name = prefix + img_name
            new_txt_name = prefix + txt_name

            # 目标文件完整路径
            dst_img = os.path.join(target_images_dir, new_img_name)
            dst_txt = os.path.join(target_labels_dir, new_txt_name)

            # 复制并重命名
            shutil.copy(src_img, dst_img)
            shutil.copy(src_txt, dst_txt)

            success_count += 1

    print(f"✅ 完美合入 {success_count} 组图片和标签到主数据集！")
    print("⚠️ 别忘了去 marathon_samples/labels 删掉 cache 文件再训练哦！")


if __name__ == "__main__":
    main()
