import sys
import re
from datetime import datetime, timedelta

def normalize_time_advanced(time_str):
    """
    增强版时间标准化函数，包含更多格式验证
    """
    if not time_str or not isinstance(time_str, str):
        raise ValueError("输入必须是非空字符串")
    
    # 清理空格
    time_str = time_str.strip()
    
    try:
        # 定义正则表达式
        date_only_pattern = r'^\s*(\d{4})\s*年\s*(\d{1,2})\s*月\s*(\d{1,2})\s*日\s*$'
        datetime_pattern = r'^\s*(\d{4})\s*年\s*(\d{1,2})\s*月\s*(\d{1,2})\s*日\s*(\d{1,2})\s*时\s*(\d{1,2})\s*分\s*$'
        hours_ago_pattern = r'^\s*(\d+)\s*小时前\s*$'
        
        date_match = re.match(date_only_pattern, time_str)
        datetime_match = re.match(datetime_pattern, time_str)
        hours_ago_match = re.match(hours_ago_pattern, time_str)
        
        if datetime_match:
            year, month, day, hour, minute = datetime_match.groups()
            year, month, day = int(year), int(month), int(day)
            hour, minute = int(hour), int(minute)
        elif date_match:
            year, month, day = date_match.groups()
            year, month, day = int(year), int(month), int(day)
            hour, minute = 0, 0  # 默认时间
        elif hours_ago_match:
            hours = int(hours_ago_match.group(1))
            dt = datetime.now() - timedelta(hours=hours)
            year = dt.year
            month = dt.month
            day = dt.day
            hour = dt.hour
            #minute = dt.minute
            minute = 0
        else:
            raise ValueError(f"不支持的格式: {time_str}")
        
        # 验证日期时间的有效性
        if not (1 <= month <= 12):
            raise ValueError(f"月份必须在1-12之间: {month}")
        if not (1 <= day <= 31):
            raise ValueError(f"日期必须在1-31之间: {day}")
        if not (0 <= hour <= 23):
            raise ValueError(f"小时必须在0-23之间: {hour}")
        if not (0 <= minute <= 59):
            raise ValueError(f"分钟必须在0-59之间: {minute}")
        
        # 创建datetime对象验证日期有效性
        dt = datetime(year, month, day, hour, minute, 0)
        
        return dt.strftime("%Y-%m-%d %H:%M:%S")
        
    except ValueError as e:
        raise e
    except Exception as e:
        raise ValueError(f"时间解析失败: {e}")

if __name__ == "__main__":
    #input: 1999年12月31日23时59分
    #or input: 1999年12月31日
    #output: 1999-12-31 23:59:00 
    arg = sys.argv[1]
    print(normalize_time_advanced(arg), end="")
