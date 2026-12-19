# -*- coding:utf-8 -*-
# @FileName  :api
# @Time      :2023/9/20 15:30
# @Author    :Joker


import os

import flask
import requests
from flask import request, render_template

from weapon import Weapon
from setting import *

'''
flask： web框架，通过flask提供的装饰器@server.route()将普通函数转换为服务
'''
# 创建一个服务，把当前这个python文件当做一个服务
server = flask.Flask(__name__, static_url_path="", static_folder=static_folder, template_folder=template_folder)


# server.config['JSON_AS_ASCII'] = False
# @server.route()可以将普通函数转变为服务 的路径、请求方式
@server.route('/weapon', methods=['get'])  # 'get',
def random_weapon():
    n = int(request.values.get('n'))
    response = {
        "status code": 200,
        "total": n,
        "datalist": []
    }
    for i in range(n):
        data = Weapon().run()
        data['ico'] = 'img/'+data['ico'].split('\\')[1]
        response['datalist'].append(data)

    return response


@server.route('/weapon_viewer', methods=['get'])  # 'get',
def weapon_viewer():
    n = int(request.values.get('n'))
    data = requests.get(f'http://localhost:5000/weapon?n={n}').json()

    return render_template('index.html', data=data, number=n)  # 需要传递的参数


if __name__ == "__main__":
    server.run(host='0.0.0.0', port=5000, debug=True)
