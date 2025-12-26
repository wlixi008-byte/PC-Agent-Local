
"""
使用浏览器搜索高达图片脚本。
"""

import sys
import os
import time

# Add pc_agent to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from actions.handler import ActionHandler

def search_gundam_images():
    handler = ActionHandler()
    
    print("正在启动浏览器搜索高达图片...")
    
    handler.execute({
        "_metadata": "do",
        "action": "SearchBrowser",
        "query": "高达图片",
        "engine": "baidu",
        "browser": "default"
    })

if __name__ == "__main__":
    search_gundam_images()
