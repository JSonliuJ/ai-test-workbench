import playwright
from playwright.sync_api import sync_playwright
import time
def open_browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://www.baidu.com")
        page.get_by_placeholder() # 适用于输入框
        page.get_by_role() # 角色+名称 适用于按钮、跳转链接
        page.get_by_text() # 根据文本内容定位
        page.get_by_label() # 根据标签定位 ,except=True 必须完全匹配
        page.locator("input[placeholder='请输入搜索内容']") # 适用于定位输入框
        page.locator().click() # 点击元素
        page.locator().dblclick() # 双击
        page.locator().click(button="right") # 右键
        page.locator('源位置').drag_drop(page.locator('目标位置')) # 拖拽到目标元素
        page.mouse.move(0, 100) # 垂直向下滚动
        page.execute_script("window.scrollTo(0, document.body.scrollHeight)") # 滚动到页面底部
        page.execute_script("window.scrollTo(0, 0)") # 滚动到页面顶部
        return page, browser
if __name__ == "__main__":
    page, browser = open_browser()
    browser.close()
