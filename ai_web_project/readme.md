## playwright优势
1. 自带智能等待
2. playWright适配多标签页、弹窗、iframe页面
3. 脚本执行失败直接生成回放文件
### 1. 常见元素定位方式
```
page.get_by_placeholder() # 适用于输入框
page.get_by_role() # 角色+名称 适用于按钮、跳转链接
page.get_by_text() # 根据文本内容定位
page.get_by_label() # 根据标签定位 ,except=True 必须完全匹配
page.locator("input[placeholder='请输入搜索内容']") # 属性定位
```
### 2. 鼠标操作
```
page.locator().click() # 点击元素
page.locator().dblclick() # 双击
page.locator().click(button="right") # 右键
page.locator().hover() # 悬停
page.locator('源位置').drag_drop(page.locator('目标位置')) # 拖拽到目标元素
page.execute_script("window.scrollTo(0, document.body.scrollHeight)") # 滚动到页面底部
page.execute_script("window.scrollTo(0, 0)") # 滚动到页面顶部
```
### 3. 键盘操作
```
page.locator().press("Enter") # 按下Enter键
page.locator().press("Tab") # 按下Tab键
page.locator().press("Ctrl+C") # 按下Ctrl+C键
page.locator().press("Ctrl+V") # 按下Ctrl+V键

```