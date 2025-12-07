import pymysql
import sys
import os
import json

class MySQLManager:
    def __init__(self, table_name):
        # 数据库连接参数
        config_path = os.path.join(os.path.dirname(__file__), '../../mysql_config.json')
        with open(config_path, 'r') as f:
            config = json.load(f)
        try:
            self.table_name = table_name
            self.connection = pymysql.connect(host=config['host'],
                                            port=config['port'],
                                            user=config['username'],
                                            password=config['password'],
                                            database=config['database'])
            # 创建游标
            cursor = self.connection.cursor()
            cursor.execute(f"SHOW TABLES LIKE '{table_name}'")
            result = cursor.fetchone()
            create_cmd = "CREATE TABLE " + table_name + \
                        " (id INT AUTO_INCREMENT PRIMARY KEY, " + \
                        "url text, " + \
                        "thumb_jpg text, " + \
                        "thumb_short_title text, " + \
                        "thumb_long_title text, " + \
                        "short_title text, " + \
                        "long_title text, " + \
                        "category_0 text, " + \
                        "category_1 text, " + \
                        "category_0_processed text, " + \
                        "category_1_processed text, " + \
                        "publish_time DATETIME, " + \
                        "crawl_time DATETIME, " + \
                        "content text, " + \
                        "lead_jpg text, " + \
                        "lead_jpg_desc text, " + \
                        "source text)"
            # 如果表不存在，创建它
            if not result:
                cursor.execute(create_cmd)
            cursor.close()
        except Exception as e:
            print(f"连接数据库失败: {e}")

    def write_mysql(self, data_list):
        # 创建游标
        cursor = self.connection.cursor()

        # 2. 自动提取字段并构建SQL
        first_record = data_list[0]
        columns = list(first_record.keys())
        # 3. 构建SQL语句
        column_names = ', '.join(columns)
        placeholders = ', '.join(['%s'] * len(columns))
        insert_sql = f"INSERT INTO {self.table_name} ({column_names}) VALUES ({placeholders})"
        # 4. 提取数据值
        values = [tuple(record[col] for col in columns) for record in data_list]
        # print(insert_sql)
        # print(values)
        # 5. 执行批量插入
        affected_rows = cursor.executemany(insert_sql, values)
        self.connection.commit()

        cursor.close()
    
    def get_exist(self, key, val):
        # 创建游标
        cursor = self.connection.cursor()
        # 构建查询SQL，使用参数化查询防止SQL注入
        sql = f"SELECT 1 FROM {self.table_name} WHERE {key} = %s LIMIT 1"
        # 执行查询
        cursor.execute(sql, (val,))
        # 获取结果
        result = cursor.fetchone()
        cursor.close()
        # 如果查询到结果，返回True，否则返回False
        return result is not None
        

    def __del__(self):
        if self.connection and self.connection.open:
            self.connection.close()
        
if __name__ == "__main__":
    mysql_manager = MySQLManager("wsj_cn")
    if mysql_manager.get_exist("thumb_short_title", "xx"):
        print("exist")
