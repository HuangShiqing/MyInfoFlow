import sys

                    # "商业与经济":"business",#纽约时报中文
                    # "国际":"world",
                    # "亚太":"world",
                    # "美国":"world",
                    # "中国":"china",
                    # "科学":"technology",
                    # "科技":"technology",
                    # "观点与评论":"opinion",
                    # "国际":"world",#BBC新闻中文
                    # "中国":"china",
                    # "香港":"hk_tw",
                    # "台湾":"hk_tw",
                    # "英国":"world",
                    # "财经":"business"
def get_category(category_strs):
    category_1 = category_strs[0]
    category_2 = category_strs[1]

    if category_1 == "中东" and category_2 == "":
        return ["国际", "中东"]

    category_dict = {
                    "":"",
                    #华尔街日报中文一级   #华尔街日报中文二级
                    "金融市场":"财经",
                                "股市":("股市", "财经"),
                                "股闻天下":("股闻天下", "财经"),
                                "STREETWISE":("街头见闻", "财经"),
                                "CAPITAL ACCOUNT":("资本观察", "财经"),
                    "市场":"财经",
                    "商业":"财经",
                                "消费品":("消费品", "财经"),
                                "金融":("金融", "财经"),
                                "汽车":("汽车", "财经"),
                                "航空航天":("航空航天", "财经"),
                                "能源":("能源", "财经"),
                                "娱乐及媒体":("娱乐及媒体", "财经"),
                                "物流":("物流", "财经"),
                                "医药":("医药", "财经"),
                    "经济":"财经",
                                "中国经济":("中国经济", "财经"),
                                "美联储":("美联储", "财经"),
                    "国际":"国际",
                                "美国":("美国", "国际"),
                                "欧洲":("欧洲", "国际"),
                                "亚太":("亚太", "国际"),
                                "俄罗斯":("俄罗斯", "国际"),
                                "中东":("中东", "国际"),
                    "中国":"中国",
                                "中国洞察":("中国洞察", "中国"),
                    "科技":"科技",
                                "数字生活":("数字生活", "科技"),
                    "生活":"生活",
                                "理财":("理财", "生活"),
                                "健康":("健康", "生活"),
                                "文化":("文化", "生活"),
                                "非常之道":("非常之道", "生活"),
                    # 纽约时报中文一级
                    "商业与经济":"财经",
                    "科学":"科技",
                    "观点与评论":"观点",
                                "气候与环境":("气候与环境", "科技"),
                                "讣告":("讣告", "科技"),
                    # bbc中文一级  bbc中文二级
                    "财经":"财经",
                                "香港":("港台", "中国"),
                                "台湾":("港台", "中国"),
                                "英国":("欧洲", "国际"),
                    }
    category_processed_result = ["", ""]


    if category_1 != "" and category_2 == "":
        if category_1 in category_dict:
            result = category_dict[category_1]
            if isinstance(result, tuple):
                return [result[1],result[0]]
            else:
                return [result, ""]
        else:
            raise KeyError(f"新闻类别字典中找不到键: '{category_1}'")
    elif category_1 != "" and category_2 != "":
        if category_1 in category_dict:
            result = category_dict[category_1]
            if isinstance(result, tuple):
                pass #should not be here
            else:
                category_processed_result[0] = result
        else:
            raise KeyError(f"新闻类别字典中找不到键: '{category_1}'")

        if category_2 in category_dict:
            result = category_dict[category_2]
            if isinstance(result, tuple):
                category_processed_result[1] = result[0]
            else:
                pass #should not be here
        else:
            category_processed_result[1] = ""
    else:
        pass #should not be here

    return category_processed_result


if __name__ == "__main__":
    category_strs = ["金融市场", "股闻天下"]
    print(f"{category_strs}->{get_category(category_strs)}")

    category_strs = ["中东", ""]
    print(f"{category_strs}->{get_category(category_strs)}")

    category_strs = ["股闻天下", ""]
    print(f"{category_strs}->{get_category(category_strs)}")