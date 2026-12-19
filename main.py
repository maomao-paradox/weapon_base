# -*- coding:utf-8 -*-
# @Time     : 2021/8/30 19:55
# @FileName : bossSpider.py
# @Author   : Joker

import tkinter as tk  # 使用Tkinter前需要先导入
from tkinter import *
import weapon
import frame_history
import frame_weapon

# 第1步，实例化object，建立窗口window
window = tk.Tk()

# 第2步，给窗口的可视化起名字
window.title('武器抽卡')

# 第3步，设定窗口的大小(长 * 宽)
window.geometry('750x450')  # 这里的乘是小x

history = frame_history.Frame_history(window)
new_weapon = frame_weapon.Frame_weapon(window)
com_weapon = frame_weapon.Frame_weapon(window)

history.grid(row=0, column=0)
new_weapon.grid(row=0, column=1)
com_weapon.grid(row=0, column=2)

history.define(new_weapon, com_weapon)


# 程序主入口
def run():
    def re_run():
        random_weapon = weapon.Weapon()
        data = random_weapon.run()
        # print(ico)
        if data['ico'] == 'icons\\未知.png':
            re_run()

        else:
            # print(data)
            # history.judge(data)
            # 初始化
            history.define(new_weapon, com_weapon)
            history.run(data, new_weapon)

    for i in range(15):
        re_run()


# 第5步，在窗口界面设置放置Button按键
r = tk.Button(window, text='开始', font=('黑体', 12), width=10, height=1, command=run)
r.grid(row=1, column=0, sticky=NW)

# 第6步，主窗口循环显示
window.mainloop()

if __name__ == "__main__":
    run_code = 0
