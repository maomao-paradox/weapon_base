# -*- coding:utf-8 -*-
# @Time     : 2020/9/2 18:16
# @FileName : weapon
# @Author   : Joker

import random
import json
import os

with open('database.json', 'r') as f:
    data = f.read()
    # print(data)
    database = json.loads(data)
    # print(database)


class Weapon:
    def __init__(self):
        power = random.choice(list(database['品质'].keys()))
        self.power = int(power)
        self.weapon_quality = random.choice(database['品质'][power]['级别'])
        self.color = database['品质'][power]['颜色']
        levels = database['品质'][power]['等级']
        self.level = random.randint(levels[0], levels[1])
        self.weapon_from = random.choice(list(database['属性'].keys()))
        self.weapon_title = random.choice(database['属性'][self.weapon_from])
        self.weapon_base = random.choice(list(database['模型'].keys()))
        self.weapon_bases = random.choice(database['模型'][self.weapon_base])
        self.weapon_name = self.weapon_title + self.weapon_bases

        self.role = int((self.power ** 2) / 2 + self.level)  # 武器加成倍率
        strength = 1  # 默认权重
        # print(self.weapon_base[-4:])
        if self.weapon_base[-4:] == '（单手）':
            strength -= 0.4
        elif self.weapon_base[-4:] == '（双手）':
            strength += 0.4
        self.health = int(random.randint(5, 20) * self.role)  # 装备提供生命值
        self.mana = int(random.randint(0, 5) * self.role)  # 装备提供法力值
        physics = random.randint(3, 15) * strength * self.role  # 装备攻击力
        self.armor = int(random.randint(1, 10) * self.role)  # 装备提供护甲

        fire = random.randint(0, 3) * self.role  # 装备火焰伤害或抵抗
        ice = random.randint(0, 3) * self.role  # 装备冰冻伤害或抵抗
        electric = random.randint(0, 3) * self.role  # 装备闪电伤害或抵抗
        poison = random.randint(0, 3) * self.role  # 装备毒素伤害或抵抗

        self.attack_speed = round(random.randint(10, 20) / 10 * strength, 1)  # 攻击速度

        self.block_chance = random.randint(10, 60)  # 装备提供格挡几率
        if self.weapon_base in ['短刀（单手）', '长剑（单手）', '棍（单手）']:
            self.block_chance = int(self.block_chance * strength)
        self.lucky = random.randint(1, 50)  # 装备提供幸运值
        self.recover = 0  # 装备攻击恢复生命值或法力值
        self.elemental_damage = 0  # 元素伤害加成
        self.elemental_boost = 0  # 元素伤害加成百分比
        self.dot = 0  # 装备造成持续性伤害
        self.addition = ''  # 附加效果备注
        self.ico = None
        self.story = None

        if self.weapon_base in ['长杖（双手）']:
            self.physics = int(physics / 2)
            if self.physics == 0:
                self.physics = 1
            self.health = int(self.health / 2)
            self.mana = int(self.mana / 2)
            self.fire = int(fire * 1.5)
            self.ice = int(ice * 1.5)
            self.electric = int(electric * 1.5)
            self.poison = int(poison * 1.5)
        elif self.weapon_base in ['短杖（单手）']:
            self.physics = 0
            self.mana = int(self.mana * 1.5)
            self.fire = int(fire * 2)
            self.ice = int(ice * 2)
            self.electric = int(electric * 2)
            self.poison = int(poison * 2)
        elif self.weapon_base in ['法典（双手）']:
            self.physics = 0
            self.health = int(self.health / 2)
            self.mana = int(self.mana * 1.5)
            self.fire = int(fire * 2)
            self.ice = int(ice * 2)
            self.electric = int(electric * 2)
            self.poison = int(poison * 2)
        else:
            self.physics = int(physics * 1.5)
            self.fire = int(fire / 2)
            self.ice = int(ice / 2)
            self.electric = int(electric / 2)
            self.poison = int(poison / 2)

        self.weapon_data = {}

    def judge(self, text):
        if '：0' in text:
            text = ''
            return f'{text}'
        else:
            return f'{text}\n'

    def special(self):
        if self.weapon_title == '吞噬':
            self.addition = f'盛大胃口：每击杀一名敌人，所有属性增长0.5%'
        if self.weapon_title == '反噬':
            self.elemental_boost += (random.randint(8, 34) + self.power) / 100
            self.addition = f'元素的反噬：全元素伤害+{int(self.elemental_boost * 100)}%\n\t    全元素抗性-{int(self.elemental_boost * 100 / 2)}%'
        for a in ['吸血', '枯竭']:
            if self.weapon_title == a:
                self.recover += int(random.randint(1, 5) * self.role / (['吸血', '枯竭'].index(a) + 1))
                if self.recover == 0:
                    self.recover = 1
                if self.weapon_base in ['长杖（双手）', '短杖（单手）', '盾（单手）', '防具', '饰品']:
                    self.addition += f'{a}之力：' + ['生命', '法力'][['吸血', '枯竭'].index(a)] + f'+{self.recover}\n\t  每秒回' \
                                     + ['血', '蓝'][['吸血', '枯竭'].index(a)] + self.judge(f'+{int(self.recover / 2)}')
                else:
                    self.addition += f"{a}之力：攻击回{['血', '蓝'][['吸血', '枯竭'].index(a)]}" + self.judge(f'+{self.recover}')
                break
            else:
                continue
        for b in ['寒冰', '剧毒', '闪电', '火焰']:
            if self.weapon_title == b:
                self.elemental_damage += random.randint(1, 3) * self.role
                if self.weapon_base in ['盾（单手）', '防具', '饰品']:
                    self.addition += f'{b}晶石的魔力：' + ['冰冻', '毒素', '闪电', '火焰'][['寒冰', '剧毒', '闪电', '火焰'].index(b)] \
                                     + f'抵抗+{int(self.elemental_damage * 3 / 2)}'
                else:
                    self.ice = int(self.ice * 3 / 2 + 10 * self.level) if b == '寒冰' \
                        else int(self.ice * random.choice([0, 1 / 2, 2 / 3, 3 / 4]))
                    self.poison = int(self.ice * 3 / 2 + 10 * self.level) if b == '剧毒' \
                        else int(self.ice * random.choice([0, 1 / 2, 2 / 3, 3 / 4]))
                    self.electric = int(self.ice * 3 / 2 + 10 * self.level) if b == '闪电' \
                        else int(self.ice * random.choice([0, 1 / 2, 2 / 3, 3 / 4]))
                    self.fire = int(self.ice * 3 / 2 + 10 * self.level) if b == '火焰' \
                        else int(self.ice * random.choice([0, 1 / 2, 2 / 3, 3 / 4]))
                    self.addition += f'{b}晶石的魔力：' + ['冰冻', '毒素', '闪电', '火焰'][['寒冰', '剧毒', '闪电', '火焰'].index(b)] \
                                     + f'伤害+{int(self.elemental_damage)}'
                break
            else:
                continue
        for c in ['海妖', '地精', '魔晶', '蒸汽']:
            if self.weapon_title == c:
                over_time = int(random.randint(4, 10) - int(self.power / 3))
                dots = int(random.randint(4, 10) * self.role)
                self.dot = int(dots / over_time)
                if self.weapon_base in ['盾（单手）', '防具', '饰品']:
                    self.addition += f'{c}的诅咒：生命+{int(self.dot * 3 / 2)}\n\t    ' \
                                     + ['冰冻', '毒素', '闪电', '火焰'][
                                         ['海妖', '地精', '魔晶', '蒸汽'].index(c)] + f'抵抗+{int(self.dot / 4)}'
                else:
                    self.addition += f'{c}的诅咒：总计造成{dots}' + ['冰冻', '毒素', '闪电', '灼伤'][['海妖', '地精', '魔晶', '蒸汽'].index(c)] \
                                     + f'伤害，持续{over_time}秒'
                break
            else:
                continue

    def describe(self):
        description = None
        if self.weapon_base == '卷轴':
            self.weapon_name = self.weapon_from + self.weapon_bases
            description = f'可以使用这个卷轴将你传送至{self.weapon_from}秘境'
        elif self.weapon_base == '盾（单手）':
            description = (self.judge(f' 护  甲 ：{self.armor}')
                           + f'''格挡几率：{int(self.block_chance)}%''' + '\n'
                           + self.judge(f' 生  命 ：{self.health}')
                           + self.judge(f' 魔  法 ：{self.mana}')
                           + self.judge(f'毒素抵抗：{self.poison}')
                           + self.judge(f'火焰抵抗：{self.fire}')
                           + self.judge(f'冰冻抵抗：{self.ice}')
                           + self.judge(f'闪电抵抗：{self.electric}')
                           + self.addition)

        elif self.weapon_base == '防具':
            description = (self.judge(f' 护  甲 ：{self.armor}')
                           + self.judge(f' 生  命 ：{self.health}')
                           + self.judge(f' 魔  法 ：{self.mana}')
                           + self.judge(f'毒素抵抗：{self.poison}')
                           + self.judge(f'火焰抵抗：{self.fire}')
                           + self.judge(f'冰冻抵抗：{self.ice}')
                           + self.judge(f'闪电抵抗：{self.electric}')
                           + self.addition)

        elif self.weapon_base == '饰品':
            description = (f' 幸  运 ：{int(self.lucky)}%' + '\n'
                           + self.judge(f' 生  命 ：{self.health}')
                           + self.judge(f' 魔  法 ：{self.mana}')
                           + self.judge(f'毒素抵抗：{self.poison}')
                           + self.judge(f'火焰抵抗：{self.fire}')
                           + self.judge(f'冰冻抵抗：{self.ice}')
                           + self.judge(f'闪电抵抗：{self.electric}')
                           + self.addition)

        else:
            if self.attack_speed <= 0.6:
                speed = f'极速攻击速度（{self.attack_speed}秒）'
            elif 0.6 < self.attack_speed <= 1.2:
                speed = f'较快攻击速度（{self.attack_speed}秒）'
            elif 1.2 < self.attack_speed <= 2.0:
                speed = f'正常攻击速度（{self.attack_speed}秒）'
            elif 2.0 < self.attack_speed <= 2.6:
                speed = f'较慢攻击速度（{self.attack_speed}秒）'
            else:
                speed = f'极慢攻击速度（{self.attack_speed}秒）'
            total_damage = int((self.physics + (
                    self.poison + self.fire + self.ice + self.electric + self.elemental_damage) * (
                                        1 + self.elemental_boost)) / self.attack_speed + self.dot)
            if total_damage == 0:
                total_damage = 1
            if self.weapon_base in ['短刀（单手）', '长剑（单手）', '棍（双手）']:
                description = (f''' 伤  害 ：{total_damage}/每秒
物理伤害：{self.physics}
{speed}''' + '\n'
                               + self.judge(f'毒素伤害：{self.poison}')
                               + self.judge(f'火焰伤害：{self.fire}')
                               + self.judge(f'冰冻伤害：{self.ice}')
                               + self.judge(f'闪电伤害：{self.electric}')
                               + self.addition)

            elif self.weapon_base in ['大剑（双手）']:
                description = (f''' 伤  害 ：{total_damage}/每秒
物理伤害：{self.physics}
{speed}
格挡几率：{int(self.block_chance)}%''' + '\n'
                               + self.judge(f'毒素伤害：{self.poison}')
                               + self.judge(f'火焰伤害：{self.fire}')
                               + self.judge(f'冰冻伤害：{self.ice}')
                               + self.judge(f'闪电伤害：{self.electric}')
                               + self.addition)
            elif self.weapon_base in ['手斧（单手）', '长斧（双手）']:
                description = (f''' 伤  害 ：{total_damage}/每秒
物理伤害：{self.physics}
{speed}''' + '\n'
                               + self.judge(f'毒素伤害：{self.poison}')
                               + self.judge(f'火焰伤害：{self.fire}')
                               + self.judge(f'冰冻伤害：{self.ice}')
                               + self.judge(f'闪电伤害：{self.electric}')
                               + self.addition)

            elif self.weapon_base in ['锤（单手）', '大锤（双手）']:
                description = (f''' 伤  害 ：{total_damage}/每秒
物理伤害：{self.physics}
{speed}''' + '\n'
                               + self.judge(f'毒素伤害：{self.poison}')
                               + self.judge(f'火焰伤害：{self.fire}')
                               + self.judge(f'冰冻伤害：{self.ice}')
                               + self.judge(f'闪电伤害：{self.electric}')
                               + self.addition)

            elif self.weapon_base == '矛（双手）':
                description = (f''' 伤  害 ：{total_damage}/每秒
物理伤害：{self.physics}
{speed}''' + '\n'
                               + self.judge(f'毒素伤害：{self.poison}')
                               + self.judge(f'火焰伤害：{self.fire}')
                               + self.judge(f'冰冻伤害：{self.ice}')
                               + self.judge(f'闪电伤害：{self.electric}')
                               + self.addition)

            elif self.weapon_base == '爪（单手）':
                description = (f''' 伤  害 ：{total_damage}/每秒
物理伤害：{self.physics}
{speed}''' + '\n'
                               + self.judge(f'毒素伤害：{self.poison}')
                               + self.judge(f'火焰伤害：{self.fire}')
                               + self.judge(f'冰冻伤害：{self.ice}')
                               + self.judge(f'闪电伤害：{self.electric}')
                               + self.addition)

            elif self.weapon_base == '暗器（单手）':
                description = (f''' 伤  害 ：{total_damage}/每秒
物理伤害：{self.physics}
{speed}''' + '\n'
                               + self.judge(f'毒素伤害：{self.poison}')
                               + self.judge(f'火焰伤害：{self.fire}')
                               + self.judge(f'冰冻伤害：{self.ice}')
                               + self.judge(f'闪电伤害：{self.electric}')
                               + self.addition)

            elif self.weapon_base == '拳套（单手）':
                description = (f''' 伤  害 ：{total_damage}/每秒
物理伤害：{self.physics}
{speed}''' + '\n'
                               + self.judge(f'毒素伤害：{self.poison}')
                               + self.judge(f'火焰伤害：{self.fire}')
                               + self.judge(f'冰冻伤害：{self.ice}')
                               + self.judge(f'闪电伤害：{self.electric}')
                               + self.addition)

            elif self.weapon_base == '手枪（单手）':
                description = (f''' 伤  害 ：{total_damage}/每秒
物理伤害：{self.physics}
{speed}''' + '\n'
                               + self.judge(f'毒素伤害：{self.poison}')
                               + self.judge(f'火焰伤害：{self.fire}')
                               + self.judge(f'冰冻伤害：{self.ice}')
                               + self.judge(f'闪电伤害：{self.electric}')
                               + self.addition)

            elif self.weapon_base == '散弹枪（双手）':
                description = (f''' 伤  害 ：{total_damage}/每秒
物理伤害：{self.physics}
{speed}''' + '\n'
                               + self.judge(f'毒素伤害：{self.poison}')
                               + self.judge(f'火焰伤害：{self.fire}')
                               + self.judge(f'冰冻伤害：{self.ice}')
                               + self.judge(f'闪电伤害：{self.electric}')
                               + self.addition)

            elif self.weapon_base == '炮（双手）':
                description = (f''' 伤  害 ：{total_damage}/每秒
物理伤害：{self.physics}
{speed}''' + '\n'
                               + self.judge(f'毒素伤害：{self.poison}')
                               + self.judge(f'火焰伤害：{self.fire}')
                               + self.judge(f'冰冻伤害：{self.ice}')
                               + self.judge(f'闪电伤害：{self.electric}')
                               + self.addition)

            elif self.weapon_base == '弓弩（双手）':
                description = (f''' 伤  害 ：{total_damage}/每秒
物理伤害：{self.physics}
{speed}''' + '\n'
                               + self.judge(f'毒素伤害：{self.poison}')
                               + self.judge(f'火焰伤害：{self.fire}')
                               + self.judge(f'冰冻伤害：{self.ice}')
                               + self.judge(f'闪电伤害：{self.electric}')
                               + self.addition)

            elif self.weapon_base == '长杖（双手）':
                description = (f''' 伤  害 ：{total_damage}/每秒''' + '\n'
                               + f'物理伤害：{self.physics}' + '\n'
                               + f'{speed}' + '\n'
                               + self.judge(f' 生  命 ：{self.health}')
                               + self.judge(f' 魔  法 ：{self.mana}')
                               + self.judge(f'毒素伤害：{self.poison}')
                               + self.judge(f'火焰伤害：{self.fire}')
                               + self.judge(f'冰冻伤害：{self.ice}')
                               + self.judge(f'闪电伤害：{self.electric}')
                               + self.addition)

            elif self.weapon_base == '短杖（单手）':
                description = (f''' 伤  害 ：{total_damage}/每秒''' + '\n'
                               + f'{speed}' + '\n'
                               + self.judge(f' 魔  法 ：{self.mana}')
                               + self.judge(f'毒素伤害：{self.poison}')
                               + self.judge(f'火焰伤害：{self.fire}')
                               + self.judge(f'冰冻伤害：{self.ice}')
                               + self.judge(f'闪电伤害：{self.electric}')
                               + self.addition)

            elif self.weapon_base == '法典（双手）':
                description = (f''' 伤  害 ：{total_damage}/每秒''' + '\n'
                               + f'{speed}' + '\n'
                               + self.judge(f' 生  命 ：{self.health}')
                               + self.judge(f' 魔  法 ：{self.mana}')
                               + self.judge(f'毒素伤害：{self.poison}')
                               + self.judge(f'火焰伤害：{self.fire}')
                               + self.judge(f'冰冻伤害：{self.ice}')
                               + self.judge(f'闪电伤害：{self.electric}')
                               + self.addition)

        # print(self.describe)
        return description

    def run(self):
        def ico_creat(ic=0):
            ico = 'icons\\' + [self.weapon_title, self.weapon_quality][ic] + self.weapon_bases + '.png'
            if os.path.exists(ico):
                pass
            else:
                ic += 1
                if ic < 2:
                    ico = ico_creat(ic)
                else:
                    ico = 'icons\\未知.png'
            return ico

        self.ico = ico_creat()

        self.special()

        try:
            sq = database['神器'][self.weapon_quality + self.weapon_name + str(self.level)]
            self.weapon_name = sq['name']
            self.physics = sq['physics']
            self.attack_speed = sq['attack_speed']
            self.fire = sq['fire']
            self.ice = sq['ice']
            self.electr = sq['electr']
            self.poison = sq['poison']
            self.story = sq['story']
        except:
            pass

        description = self.describe()

        # 表单
        self.weapon_data = {'quality': self.weapon_quality,
                            'color': self.color,
                            'from': self.weapon_from,
                            'title': self.weapon_title,
                            'base': self.weapon_base,
                            'bases': self.weapon_bases,
                            'name': self.weapon_name,
                            'level': self.level,
                            'description': description,
                            'story': self.story,
                            'ico': self.ico,
                            'display': True}

        return self.weapon_data


if __name__ == '__main__':
    for i in range(10):
        random_weapon = Weapon()
        random_weapon.run()
        print(random_weapon.weapon_data)
