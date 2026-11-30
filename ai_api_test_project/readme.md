## common层
### 1. http_client.py 
1. httpclient.py 提示词
```
使用 Python requests 库写一个极简 HTTP 工具类 HttpClient，要求如下：
1. 内部使用 requests.Session 实现会话保持
2. 直接 base_url 拼接 path（不做斜杠裁剪）
3. send 方法默认请求方式为 GET，可手动传 POST/DELETE等等，设置异常处理
4. 内置基础日志打印请求地址与状态码
5. 设置 15 秒超时
6. 提供 get/post/delete/put 便捷方法
请生成完整可运行的代码，放在C:\Users\jieliu666\python3_code\sublime_text03\05project\HCsource\ai_api_test_project\common目录下：
- 创建 http_client.py 存放工具类
```
### 2. 代码审核
```
请审核刚刚生成的HttpCl1ent实现代码，要求：
1．使用Session会话保持
2. base_url直接拼接path
3. sendt默认GET方法
4.日志打印请求地址和状态码
5.15秒超时
6.提供get/post/put/delete方法
请直接告诉我：代码是否正确？有什么问题？
```
## mysql_handler.py
### 1. mysql_handler.py 提示词
```
使用 pymysql 库写一个 MySQL 操作工具类 MySQLHandler（单连接模式），要求如下：       
  1. 构造函数接收连接参数（host/user/password/database/port/charset），内部使用       
  pymysql.connect 建立数据库连接
  2. 采用单连接模式，不启用连接池；设置 15 秒超时（connect_timeout=15），字符集默认   
  utf8mb4，游标默认 DictCursor（返回字典格式结果）
  3. 内置 logging 日志，记录以下内容：
     - 连接成功/失败及连接信息（host:port/database）
     - SQL 执行语句、执行状态（成功/失败）
     - 影响行数或查询返回记录数
     - 异常信息及回滚操作
  4. 提供以下方法：
     - execute(sql, params=None)：执行增删改 SQL，返回影响行数，失败自动回滚
     - fetch_one(sql, params=None)：单行查询，返回第一条记录的 dict，无结果返回 None  
     - fetch_all(sql, params=None)：多行查询，返回 list[dict]
  5. 所有 SQL 必须使用 %s 占位符进行参数化查询，严禁字符串拼接，防止 SQL 注入
  6. 提供 close() 方法关闭数据库连接
  请生成完整可运行代码，放在以下目录：
  C:\Users\jieliu666\python3_code\sublime_text03\05project\HCsource\ai_api_test_projec  t\common\mysql_handler.py

  代码风格要求：
  - 类属性用类型注解标注
  - 每个方法包含 docstring
  - 注释使用中文
```
