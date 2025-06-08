import cv2
import os


dir_path="C:\\Users\\AsahiMio\\Pictures\\data\\JPEGImages"
files=os.listdir(dir_path)
for file in files:
    img_path=dir_path + "/" + file
    img=cv2.imread(img_path)
    resized_imag=cv2.resize(img,(400,400),interpolation=cv2.INTER_CUBIC)
    resize_path="C:\\Users\\AsahiMio\\Pictures\\data\\resize" + "/" + file
    print(resize_path)
    cv2.imwrite(resize_path,resized_imag)