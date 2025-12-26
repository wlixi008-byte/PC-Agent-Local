"""
Script to search for cheap Gundam models using the PC Agent's browser skill.
"""

import sys
import os
import time

# Add pc_agent to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from actions.handler import ActionHandler

def search_gundam_info():
    handler = ActionHandler()
    
    print("正在启动浏览器搜索...")
    
    # 1. 搜索推荐列表
    print("1. 搜索: 100元以下高达模型推荐")
    handler.execute({
        "_metadata": "do",
        "action": "SearchBrowser",
        "query": "2024 100元以下 高达模型 推荐 性价比",
        "browser": "edge"
    })
    time.sleep(1) # Wait a bit to ensure browser handles the request
    
    # 2. 搜索 EG 牛高达 价格
    print("2. 搜索: 万代 EG 牛高达 价格")
    handler.execute({
        "_metadata": "do",
        "action": "SearchBrowser",
        "query": "万代 EG RX-93 牛高达 价格",
        "browser": "edge"
    })
    time.sleep(1)
    
    # 3. 搜索 EG 强袭高达 价格
    print("3. 搜索: 万代 EG 强袭高达 价格")
    handler.execute({
        "_metadata": "do",
        "action": "SearchBrowser",
        "query": "万代 EG 强袭高达 价格",
        "browser": "edge"
    })
    time.sleep(1)
    
    # 4. 搜索测评视频
    print("4. 搜索: EG高达 测评视频")
    handler.execute({
        "_metadata": "do",
        "action": "SearchBrowser",
        "query": "site:bilibili.com 万代 EG 高达 测评",
        "browser": "edge"
    })

if __name__ == "__main__":
    search_gundam_info()
