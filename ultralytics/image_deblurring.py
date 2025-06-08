import cv2
import os

image_dir="C:\\Users\\AsahiMio\\Pictures\\data\\resize"
image_files=[f for f in os.listdir(image_dir) if f.endswith(('.jpg','.png'))]
for image_file in image_files:
    img = cv2.imread(os.path.join(image_dir,image_file))
    gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    mean_val=cv2.mean(gray)[0]
    print(mean_val)


    # 如果平均灰度值小于130， 则认为图像质量不好， 将其删除
    if mean_val<130:
        os.remove(os.path.join(image_dir,image_file))
