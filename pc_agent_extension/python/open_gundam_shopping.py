"""打开电商网站搜索 100 元以内的高达并便于下单"""

import urllib.parse
from actions import ActionHandler


def open_gundam_under_100():
    handler = ActionHandler()
    query = "高达 模型 价格 0-100"
    q = urllib.parse.quote_plus(query)

    # 淘宝：直接搜索关键词
    taobao = f"https://s.taobao.com/search?q={q}"
    # 京东：关键词 + 价格区间参数（部分站点会忽略，但便于用户二次筛选）
    jd = f"https://search.jd.com/Search?keyword={q}&enc=utf-8&price=0-100"
    # 拼多多：关键词搜索
    pdd = f"https://mobile.yangkeduo.com/search_result.html?search_key={q}"

    for url in (taobao, jd, pdd):
        handler.execute({
            "_metadata": "do",
            "action": "OpenURL",
            "url": url,
        })


if __name__ == "__main__":
    open_gundam_under_100()

