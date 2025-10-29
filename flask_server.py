from flask import Flask, jsonify, request
import pymysql
import json

app = Flask(__name__)

# 数据库配置
with open('mysql_config.json', 'r') as f:
    config = json.load(f)

@app.route('/api/news', methods=['GET'])
def get_articles():
    # 获取参数
    category = request.args.get('category', default='business')
    num = int(request.args.get('num', default='10'))
    offset = int(request.args.get('offset', default='0'))
    
    # 连接数据库
    connection = pymysql.connect(host=config['host'],
                                 port=config['port'],
                                 user=config['username'],
                                 password=config['password'],
                                 database=config['database'])
    try:
        with connection.cursor(pymysql.cursors.DictCursor) as cursor:
            # 注意 SQL 注入安全，参数化查询！
            sql = """
            SELECT source, category, thumb_jpg, title_short, title, lead_jpg, lead_jpg_desc, content, jpg, jpg_desc, publish_time, crawl_time, category_processed
            FROM `纽约时报`
            WHERE category_processed = %s
            ORDER BY publish_time DESC
            LIMIT %s OFFSET %s
            """
            #sql = """
            #SELECT id, source, category, thumb_jpg, title_short, title, lead_jpg, lead_jpg_desc, content, jpg, jpg_desc, publish_time, crawl_time, category_processed
            #FROM nt
            #WHERE category = %s
            #ORDER BY publish_time
            #LIMIT %s
            #"""

            cursor.execute(sql, (category, num, offset))
            result_data = cursor.fetchall()
    finally:
        connection.close()
    
    # 构造返回
    return jsonify({
        "reason": "success!",
        "result": {"data": result_data}
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8100)
