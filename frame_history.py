# -*- coding:utf-8 -*-
# @Time     : 2022/9/18 17:30
# @FileName : history_list
# @Author   : 安茂星

import tkinter as tk
import tkinter.ttk as ttk
from tkinter import *
import json


class Frame_history(Frame):
    def __init__(self, master=None):
        super().__init__(master)

        with open('database.json', 'r') as f:
            data = f.read()
            # print(data)
            self.database = json.loads(data)

        self.qual = []
        for q in list(self.database['品质'].keys()):
            self.qual.append(self.database['品质'][q]["颜色"])
        self.tit = list(self.database['属性'].keys())
        self.base = list(self.database['模型'].keys())

        self.weapons = {}

        def Wheel(event):  # 鼠标滚轮动作
            self.weapon_box.yview_scroll(int(-1 * (event.delta / 120)), "units")
            return "break"

        def ScrollCommand(*xx):  # 在滚动条上点击、拖动等动作
            self.weapon_box.yview(*xx)

        self.label = tk.Label(self,
                              bg='white', fg=None,
                              font=('黑体', 14), anchor='s',
                              width=30, height=1,
                              text='历史记录')

        self.com_level = ttk.Combobox(self, width=8, value=["全部", "1-40", "41-70", "71-90", "91-99", "100"])  # #创建下拉菜单
        self.com_level.current(0)  # #设定下拉菜单的默认值为第1个
        self.com_qual = ttk.Combobox(self, width=8, value=(["全部"] + self.qual))  # #创建下拉菜单
        self.com_qual.current(0)  # #设定下拉菜单的默认值为第1个
        self.com_from = ttk.Combobox(self, width=8, value=(["全部"] + self.tit))  # #创建下拉菜单
        self.com_from.current(0)  # #设定下拉菜单的默认值为第1个
        self.com_froms = ttk.Combobox(self, width=8)
        self.com_base = ttk.Combobox(self, width=8, value=(["全部"] + self.base))  # #创建下拉菜单
        self.com_base.current(0)  # #设定下拉菜单的默认值为第1个
        self.com_bases = ttk.Combobox(self, width=8)  # #创建下拉菜单

        # 左侧列表
        self.weapon_box = Listbox(self,
                                  width=30, height=15,
                                  font=('黑体', 14),
                                  fg='blue', bg='black')
        # 滚动条
        scrollbar = tk.Scrollbar(self, orient="vertical", command=ScrollCommand)
        self.weapon_box.configure(yscrollcommand=scrollbar.set)
        # 绑定动作
        self.weapon_box.bind("<MouseWheel>", Wheel)
        scrollbar.bind("<MouseWheel>", Wheel)

        # 历史记录
        self.label.grid(row=0, column=0, columnspan=3, sticky=NW)
        self.com_level.grid(row=1, column=0)
        self.com_qual.grid(row=2, column=0)
        self.com_from.grid(row=1, column=1)
        self.com_froms.grid(row=2, column=1)
        self.com_base.grid(row=1, column=2)
        self.com_bases.grid(row=2, column=2)

        self.weapon_box.grid(row=3, column=0, columnspan=3, rowspan=3, sticky=NW)
        scrollbar.grid(row=3, column=3, rowspan=3, sticky=NS)

    def judge(self, data):
        data['display'] = True
        judges = {
            'color': self.com_qual.get() if self.com_qual.get() != '全部' else None,
            'from': self.com_from.get() if self.com_from.get() != '全部' else None,
            'title': self.com_froms.get() if self.com_froms.get() != '全部' else None,
            'base': self.com_base.get() if self.com_base.get() != '全部' else None,
            'bases': self.com_bases.get() if self.com_bases.get() != '全部' else None,
            'level': self.com_level.get() if self.com_level.get() != '全部' else None  # 文本形式
        }
        # print(judges)
        for j in list(judges.keys()):
            if judges[j]:
                if j != 'level':
                    if judges[j] == data[j]:
                        data['display'] = True  # 可以展示
                    else:
                        data['display'] = False  # 不可以展示
                        break
                else:
                    # print(judges[j], judges[j][0], judges[j][1], data[j])
                    try:
                        if data[j] == int(judges[j]):
                            data['display'] = True
                        else:
                            data['display'] = False  # 不可以展示
                            break
                    except:
                        pass
                    try:
                        if int(judges[j].split('-')[0]) <= data[j] <= int(judges[j].split('-')[1]):
                            data['display'] = True
                            # 可以展示
                        else:
                            data['display'] = False  # 不可以展示
                            break
                    except:
                        pass

            else:
                pass

    def run(self, data, new):
        self.judge(data)
        key = data['quality'] + data['name'] + '    ' + str(data['level'])+'级'
        self.weapons[key] = data

        def text_insert(text, txt):
            text.insert(END, txt)
            text.see(END)
            text.update()

        if data['display']:
            # name_list.append(data["name"])
            text_insert(self.weapon_box, key)
            self.weapon_box.itemconfig(END, foreground=data["color"])
            new.refresh_data(data)
        else:
            pass

    def select(self, new):
        self.weapon_box.delete(0, END)

        for w in self.weapons:
            # print(w)
            data = self.weapons[w]
            self.run(data, new)

    def define(self, new, com):
        # 筛选
        def mouse_select(event):
            self.select(new)

        def open_tit(event):
            if self.com_from.get() != '全部':
                self.com_froms['value'] = ["全部"] + self.database['属性'][self.com_from.get()]  # #创建下拉菜单
                self.com_froms.current(0)  # #设定下拉菜单的默认值为第1个
            else:
                self.com_froms['value'] = ["全部"]
                self.com_froms.current(0)
            mouse_select(new)

        def open_base(event):
            if self.com_base.get() != '全部':
                self.com_bases['value'] = ["全部"] + self.database['模型'][self.com_base.get()]  # #创建下拉菜单
                self.com_bases.current(0)  # #设定下拉菜单的默认值为第1个
            else:
                self.com_bases['value'] = ["全部"]
                self.com_bases.current(0)
            mouse_select(new)

        self.com_level.bind("<<ComboboxSelected>>", mouse_select)
        self.com_qual.bind("<<ComboboxSelected>>", mouse_select)
        self.com_from.bind("<<ComboboxSelected>>", open_tit)
        self.com_froms.bind("<<ComboboxSelected>>", mouse_select)
        self.com_base.bind("<<ComboboxSelected>>", open_base)
        self.com_bases.bind("<<ComboboxSelected>>", mouse_select)

        def view_weapon(event):
            select = self.weapon_box.get(self.weapon_box.curselection())
            # print(select)
            data = self.weapons[select]
            # print(data)
            new.refresh_data(data)

        self.weapon_box.bind('<Double-Button-1>', view_weapon)

        def compare_weapon(event):
            select = self.weapon_box.get(self.weapon_box.curselection())
            data = self.weapons[select]
            # print(data)
            com.refresh_data(data)

        self.weapon_box.bind('<Double-Button-3>', compare_weapon)


if __name__ == '__main__':
    root = tk.Tk()
    # 第2步，给窗口的可视化起名字
    root.title('历史栏')
    # 第3步，设定窗口的大小(长 * 宽)
    root.geometry('900x500')  # 这里的乘是小x
    frame = Frame_history(root)
    frame.grid(row=0, column=0)

    root.mainloop()
