import webbrowser
import urllib.parse

def open_taobao_search():
    # Base URL for Taobao Search
    base_url = "https://s.taobao.com/search"
    
    # Search criteria
    # We include the price hint in the keywords to help narrow results
    query = "阿迪达斯裤子 300元左右"
    
    # Construct the full URL
    search_url = f"{base_url}?q={urllib.parse.quote(query)}"
    
    print(f"正在为您打开淘宝搜索页面: {query}")
    print("注意：作为一个AI助手，我可以帮您打开商品搜索页面，但无法直接登录您的账户进行支付购买。")
    
    webbrowser.open(search_url)

if __name__ == "__main__":
    open_taobao_search()
