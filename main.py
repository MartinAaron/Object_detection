from ultralytics import YOLO


def main():
    model = YOLO(r"D:\Code\Python\ObjectDetection\runs\pose\train7\weights\best.pt")

    model.train(
        data=r"./marathon_samples/data.yaml",
        epochs=150,
        imgsz=1024,
        batch=4,
        device=0,
        # workers=0
    )


if __name__ == "__main__":
    main()