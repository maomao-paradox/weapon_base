# -*- coding:utf-8 -*-
# @FileName  :rename
# @Time      :2023/2/27 10:47
# @Author    :Joker
# 导入os包，因为os.listdir，os.rename都属于os包的函数

import os

# 指定原始文件夹（相对路径）
p1 = './icons/'
# 指定重命名后存储文件夹（相对路径）
p2= './newIcons/'
if not os.path.exists(p2):
    os.makedirs(p2)
# 获取当前路径下的所有文件名
img_names = os.listdir(p1)
index = 1
# 打印文件夹下的数量
print(len(img_names))
# 循环读取文件，批操作文件名重命名
for each_img in img_names:
    # 获取文件路径，后面重命名需要对每一个文件的路径进行操作
    src_path = p1 + each_img
    # 新文件名（）自定义 此处为 logo_index.jpg
    dst_path = p2 + each_img
    try:
        dst_path = p2 + each_img.replace('（双手）', '')
        break
    except:
        pass
    try:
        dst_path = p2 + each_img.replace('（单手）', '')
        print("第{}个文件，{}已重命名为{}".format(index, each_img, dst_path))
        break
    except:
        pass
    finally:
        os.rename(src_path, dst_path)
        print("第{}个文件，{}已重命名为{}".format(index, each_img, dst_path))
        index = index + 1
