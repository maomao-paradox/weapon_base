# coding=utf-8
# 同步数据到数据库

import pymysql, json

with open("database.json", 'r') as f:
    data = json.load(f)

print(data)

with pymysql.connect(host='192.168.149.132', port=3306, user='root', password='1234') as sql:
    cursor = sql.cursor()

    cursor.execute("use weapon_database;")

    # """
    # weapon_quality
    # """
    # cursor.execute("select * from weapon_quality")
    # desc = cursor.description
    # # print(desc)
    # columns = [d[0] for d in desc]
    # print(columns)
    # for k, v in data['品质'].items():
    #     qid = int(k)
    #     quality = ','.join(v['级别'])
    #     level_down = v['等级'][0]
    #     level_top = v['等级'][1]
    #     color = v['颜色']
    #     insert_sql = "insert into weapon_quality value(%d,'%s',%d,%d,'%s');" % (qid, quality,level_down, level_top, color)
    #     print(insert_sql)
    #     cursor.execute(insert_sql)
    #     cursor.execute("commit;")

    # """
    # weapon_source
    # """
    # cursor.execute("select * from weapon_source")
    # desc = cursor.description
    # # print(desc)
    # columns = [d[0] for d in desc]
    # print(columns)
    # for k, v in data['属性'].items():
    #     source = k
    #     title = ','.join(v)
    #     insert_sql = "insert into weapon_source(source,title) value('%s','%s');" % (source,title)
    #     print(insert_sql)
    #     cursor.execute(insert_sql)
    #     cursor.execute("commit;")

    #
    # """
    # weapon_base
    # """
    # cursor.execute("select * from weapon_base")
    # desc = cursor.description
    # # print(desc)
    # columns = [d[0] for d in desc]
    # print(columns)
    # for k, v in data['模型'].items():
    #     kind = k
    #     base = ','.join(v)
    #     insert_sql = "insert into weapon_base value('%s','%s');" % (kind,base)
    #     print(insert_sql)
    #     cursor.execute(insert_sql)
    #     cursor.execute("commit;")

    """
    weapon_special
    """
    cursor.execute("select * from weapon_special")
    desc = cursor.description
    # print(desc)
    columns = [d[0] for d in desc]
    print(columns)
    for k, v in data['神器'].items():
        name = v['name']
        physics = v['physics']
        attack_speed = v['attack_speed']
        fire = v['fire']
        ice = v['ice']
        electr = v['electr']
        poison = v['poison']
        story = v['story']
        title = v['title']
        quality = v['quality']
        level = v['level']
        base = v['base']
        bases = v['bases']
        insert_sql = "insert into weapon_special(name, physics, attack_speed, fire, ice, electr, poison, story,title,quality,leve,base,bases) value('%s',%d,%.1f,%d,%d,%d,%d,'%s','%s','%s',%d,'%s','%s');" % ( name, physics, attack_speed, fire, ice, electr, poison, story, title, quality, level, base,bases)
        print(insert_sql)
        cursor.execute(insert_sql)
        cursor.execute("commit;")
