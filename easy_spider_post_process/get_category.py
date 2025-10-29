import sys

arg = sys.argv[1]
category_dict = {"商业与经济":"business",#纽约时报中文
                 "国际":"world",
                 "亚太":"world",
                 "美国":"world",
                 "中国":"china",
                 "科学":"technology",
                 "科技":"technology",
                 "观点与评论":"opinion",
                 "国际":"world",#BBC新闻中文
                 "中国":"china",
                 "香港":"hk_tw",
                 "台湾":"hk_tw",
                 "英国":"world",
                 "财经":"business"
                 }

print(category_dict[arg], end="")
