from ultralytics import YOLO
# 加载训练好的模型，改为自己的路径
model = YOLO('C:\\Users\\AsahiMio\\Downloads\\ultralytics-main\\ultralytics-main\\ultralytics\\runs\detect\\train28\\weights\\best.pt')
# 修改为自己的图像或者文件夹的路径
source = 'C:\\Users\\AsahiMio\\Pictures\\data\\VOCdevkit\\test\\images\\Snipaste_2025-05-04_22-30-54.jpg' #修改为自己的图片路径及文件名
# 运行推理，并附加参数
model.predict(source, save=True)