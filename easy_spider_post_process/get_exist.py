import pymysql
import sys
import os
import json

# 数据库连接参数
config_path = os.path.join(os.path.dirname(__file__), '../mysql_config.json')
with open(config_path, 'r') as f:
    config = json.load(f)
connection = pymysql.connect(host=config['host'],
                             port=config['port'],
                             user=config['username'],
                             password=config['password'],
                             database=config['database'])
# 创建游标
cursor = connection.cursor()

table_name = sys.argv[1]
key_word = sys.argv[2]

query = "SELECT COUNT(*) FROM `{}` WHERE title_short LIKE %s".format(table_name)
cursor.execute(query, ('%' + key_word + '%',))
count = cursor.fetchone()[0]
if count > 0:
    print("1", end="")#print("存在")
else:
    print("0", end="")#print("不存在")
