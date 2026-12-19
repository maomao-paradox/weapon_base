# -*- coding:utf-8 -*-
# @FileName  :demo
# @Time      :2023/9/20 15:42
# @Author    :Joker

import json
import yaml


def write_yml():
    with open('database.json', 'r') as f:
        data = json.load(f)

    yaml_data = yaml.dump(data, indent=5, sort_keys=False, allow_unicode=True)  # 将字典的内容转换为yaml格式的字符串
    with open('data.yml', 'w+', encoding='utf-8') as fb:
        fb.write(yaml_data)


def read_yml():
    with open('data.yml', 'r', encoding='utf-8') as f:
        yaml_data = yaml.load(f, Loader=yaml.FullLoader)

    return yaml_data


if __name__ == '__main__':
    print(read_yml())
