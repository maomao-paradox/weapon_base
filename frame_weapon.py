# -*- coding:utf-8 -*-
# @Time     : 2022/9/18 17:30
# @FileName : weapon_frame
# @Author   : 安茂星

import tkinter as tk
from tkinter import *
from PIL import Image, ImageTk  # pillow 模块


class Frame_weapon(Frame):
    def __init__(self, master=None):
        super().__init__(master)

        self.var_level = tk.StringVar()
        self.var_from = tk.StringVar()
        self.var_story = tk.StringVar()
        self.var_name = tk.StringVar()
        self.var_quality = tk.StringVar()
        self.var_des = tk.StringVar()

        # 设置图片
        self.l_image = tk.Label(self, bg='black', width=95, height=73)

        # 装备等级栏
        self.label_level = tk.Label(self,
                                    bg='black', fg='white',
                                    font=('黑体', 14), anchor='ne',
                                    width=32, height=1,
                                    textvariable=self.var_level)
        # 武器名字栏
        self.label_name = tk.Label(self,
                                   bg='black',
                                   font=('隶书', 18), anchor='nw',
                                   width=27, height=1,
                                   textvariable=self.var_name)
        # 武器品质栏
        self.label_quality = tk.Label(self,
                                      bg='black',
                                      font=('黑体', 12), anchor='nw',
                                      width=40, height=1,
                                      textvariable=self.var_quality)
        # 武器描述栏
        self.label_des = tk.Label(self,
                                  bg='black', fg='white',
                                  font=('黑体', 14), anchor='nw', justify='left',
                                  width=42, height=13,
                                  textvariable=self.var_des)
        # 装备故事
        self.label_story = tk.Label(self,
                                   bg='black', fg='lightgrey',
                                   font=('黑体', 10), anchor='nw',
                                   width=60, height=1,
                                   textvariable=self.var_story)

        # 装备来源
        self.label_from = tk.Label(self,
                                   bg='black', fg='lightgrey',
                                   font=('黑体', 12), anchor='nw',
                                   width=53, height=1,
                                   textvariable=self.var_from)

        self.l_image.grid(row=0, column=0, rowspan=4, padx=0, sticky=NW)
        self.label_level.grid(row=0, column=1, padx=0, sticky=NW)
        self.label_name.grid(row=1, column=1, rowspan=1, padx=0, sticky=NW)
        self.label_quality.grid(row=3, column=1, padx=0, sticky=NW)
        self.label_des.grid(row=4, column=0, padx=0, columnspan=2, sticky=NW)
        self.label_story.grid(row=5, column=0, padx=0, columnspan=2, sticky=NW)
        self.label_from.grid(row=6, column=0, padx=0, columnspan=2, sticky=NW)

        # 默认
        define_ico = '未知.png'
        image = Image.open(define_ico)
        img = ImageTk.PhotoImage(image.resize((54, 54)))  # 执行此函数之前， Tk() 必须已经实例化。
        self.l_image.config(image=img)
        self.l_image.image = img  # keep a reference

    def refresh_data(self, data):
        # 需要刷新数据的操作
        self.display(data)  # 自动投注，不需要可关闭

    def display(self, data):
        self.label_name['fg'] = data["color"]
        self.label_quality['fg'] = data["color"]
        self.var_level.set(f'{data["level"]}级')
        self.var_name.set(data["name"])
        self.var_quality.set(data["quality"] + " " + data["base"])
        self.var_story.set(data['story'] if data['story'] else '')
        self.var_from.set(data["from"])
        # print(name)
        self.var_des.set(data['description'])
        image = Image.open(data['ico'])
        img = ImageTk.PhotoImage(image.resize((54, 54)))  # 执行此函数之前， Tk() 必须已经实例化。
        self.l_image.config(image=img)
        self.l_image.image = img  # keep a reference


if __name__ == '__main__':
    root = tk.Tk()
    # 第2步，给窗口的可视化起名字
    root.title('武器栏')
    # 第3步，设定窗口的大小(长 * 宽)
    root.geometry('900x500')  # 这里的乘是小x
    frame = Frame_weapon(root)
    frame.grid(row=0, column=0)

    data = {'quality': '传说的',
            'color': 'red',
            'from': '古代遗迹',
            'title': '远古战神',
            'base': '长斧（双手）',
            'bases': '战斧',
            'name': '远古战神战斧',
            'level': 77,
            'description': ' 伤  害 ：1662/每秒\n较快攻击速度（0.8秒）\n 魔  法 ：142\n毒素伤害：190\n火焰伤害：570\n闪电伤害：570\n',
            'story': '据说是某位巨人曾使用过的武器……',
            'ico': 'icons\\战斧.png',
            'display': True}

    frame.refresh_data(data)

    root.mainloop()
