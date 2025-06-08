from ultralytics import YOLO
import cv2

# 加载YOLOv8姿态估计模型
model = YOLO("yolov8n-pose.pt")

# 对单张图像推理
results = model("C:\\Users\\AsahiMio\\Downloads\\ultralytics-main\\ultralytics-main\\ultralytics\\assets\\bus.jpg")

# 提取检测结果中的关键点
for result in results:
    keypoints = result.keypoints  # 姿态关键点对象
    for kp in keypoints:
        # kp.xy: 关键点的像素坐标，形状为(num_keypoints, 2)
        # kp.conf: 关键点的置信度，形状为(num_keypoints,)
        print(kp.xy, kp.conf)