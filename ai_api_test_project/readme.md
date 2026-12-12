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
2. 代码审核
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
### 2.mysql_handler.py
1. mysql_handler.py 提示词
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
2. 代码审核
```
请审核刚刚生成的MySQLHandler实现代码，要求：
1. 构造函数接收连接参数（host/user/password/database/port/charset）
2. 内部使用 pymysql.connect 建立数据库连接
3. 采用单连接模式，不启用连接池；设置 15 秒超时（connect_timeout=15），字符集默认 utf8mb4，游标默认 DictCursor（返回字典格式结果）
4. 内置 logging 日志，记录以下内容：
   - 连接成功/失败及连接信息（host:port/database）
   - SQL 执行语句、执行状态（成功/失败）
   - 影响行数或查询返回记录数
   - 异常信息及回滚操作
5. 提供以下方法：
   - execute(sql, params=None)：执行增删改 SQL，返回影响行数，失败自动回滚
   - fetch_one(sql, params=None)：单行查询，返回第一条记录的 dict，无结果返回 None  
   - fetch_all(sql, params=None)：多行查询，返回 list[dict]
6. 所有 SQL 必须使用 %s 占位符进行参数化查询，严禁字符串拼接，防止 SQL 注入
7. 提供 close() 方法关闭数据库连接
请直接告诉我：代码是否正确？有什么问题？
```
### oracle_handler.py
1. oracle_handler.py 提示词
```
请生成一份基于 oracledb 库的 Oracle 数据库操作工具类
OracHandle（单连接模式），要求如下：
  1.构造函数接收连接参数（host/port/user/password/service_name），内部使用oracledb.connect 建立数据库连接，默认使用 Thin 模式（无需安装 Oracle  Client）
  2. 采用单连接模式；host/port/service_name 拼接为 Oracle 连接字符串格式`user/password@host:port/service_name` 传入 connect；设置 30秒连接超时（tcp_connect_timeout=30）；字符集默认 AL32UTF8
  3. 游标返回字典格式：使用 cursor 的 rowfactory 属性将每行转为 dict    
  4. 内置 logging 日志，记录以下内容：
     - 连接成功/失败及连接信息（host:port/service_name）
     - SQL 执行语句、执行状态（成功/失败）
     - 影响行数或查询返回记录数
     - 异常信息及回滚操作
  5. 提供以下方法：
     - execute(sql, params=None)：执行增删改SQL，返回影响行数，失败自动回滚
     - fetch_one(sql, params=None)：单行查询，返回第一条记录的dict，无结果返回 None
     - fetch_all(sql, params=None)：多行查询，返回 list[dict]
     - begin()：显式开始事务
     - commit()：显式提交事务
     - rollback()：显式回滚事务
     - is_connected()：检查数据库连接是否正常（调用self.connection.ischdrvalid() 或 connection.check_health()）
     - close()：关闭数据库连接
  6. 所有 SQL 必须使用 `:param` Oracle命名绑定参数进行参数化查询，严禁字符串拼接，防止 SQL 注入
  7. 支持上下文管理器（with 语句），进入时创建连接，退出时安全关闭资源 
  请生成完整可运行代码，放在以下目录：
  C:\Users\jieliu666\python3_code\sublime_text03\05project\HCsource\ai_api_test_project\common\oracle_handler.py
  代码风格要求：
  - 类属性用类型注解标注
  - 每个方法包含 docstring
  - 注释使用中文
  - 分隔线注释统一用 # xxx 格式（不要使用 ── ┬ ┴ 等装饰符号）
```
2. 代码审核
```
请审核刚刚生成的OracleHandler实现代码，要求：
1．使用oracledb.connect建立数据库连接
2. 采用单连接模式
3. 设置30秒连接超时
4. 字符集默认AL32UTF8
5. 游标返回字典格式
6. 内置logging日志，记录以下内容：
   - 连接成功/失败及连接信息（host:port/service_name）
   - SQL 执行语句、执行状态（成功/失败）
   - 影响行数或查询返回记录数
   - 异常信息及回滚操作
7. 提供close()方法关闭数据库连接
```
## test_cases
1. pytest生成用例
```python
## 角色
你是一个 Python 自动化测试专家，使用 pytest + HttpClient 编写接口测试用例。

## 上下文
- 项目路径：C:\xxxx\ai_api_test_project
- HttpClient 工具类已封装好，使用send 方法
- 接口文档地址：http://localhost:8000/api/v1

## 任务
为下面的接口生成 pytest 测试用例：
xx接口
如登陆-添加购物车-下单-支付
## 要求
1. 用例函数以 test_ 开头
2. 使用已封装的 HttpClient 发送请求
3. 包含断言（状态码 + 核心字段）
4. 如果有前置依赖（如 token），从全局变量获取
5. 如果有新增数据，自动清理
6. 添加打印日志便于调试
7. 中文注释说明用例目的
使用 @pytest.mark.run(order=n) 控制执行顺序（登录=1，查询=2，新增=3，修改=4，删除=5）
```

2. 审核用例
```python
## 角色
你是一个 Python 自动化测试代码审查专家。

## 任务
审核下面这段 pytest + HttpClient 的测试代码，判断它是否存在问题。

## 审核清单（逐条检查）
1. 文件名、类名、丽数名是否符合pytest命名规范？
2. 是否使用了封装的HttpCllent发送请求？
3. 断言是否完整？（HTTP状态码+业务状杰码）
4. 跨用例依赖（如token》是否在依赖失败时做了跳过处理？
5. 新若数据是否用动态数据（如时间戳）避免重复？
6. 是否有对应的清理逻辑？
7．执行顺序是否可控？
8. 是否有硬编码问题？
9. 日志用的是print还是logging?
10. 异常捕获是否处理？
## 输出要求
- 先给总体结论：✅通过 / ⚠️需修复 / ❌不通过
- 再列出每个检查项的结果（通过/不通过）
- 不通过的项，说明原因并给出修复建议
- 最后附上修复后的完整代码
```
## config层
 ### 1. Conftest 四大黄金规则  （记一下）
 ```
第一条：文件名固定死，**只能叫 conftest.py**
第二条：不需要手动 import 导入，项目下所有 test_ 开头的脚本，会**自动识别文件内全部 fixture**。 
第三条：**文件只允许写 fixture 函数**，禁止存放 test_ 开头的测试用例，否则会出现用例重复执行、执行顺序错乱。
第四条：支持分层生效，**项目根目录的 conftest 全局所有脚本生效**；子文件夹内的 conftest，**仅当前文件夹下脚本生效**，就近原则。
```
### 2. conftest + fixture + yield
**1.** 生成方式1
```
请根据我提供的接口业务场景，生成Pytest接口自动化测试代码,只需要生成conftest.py以及pytest规则的测试脚本，严格遵循以下强制规则：

【强制规范1：Conftest固件规则】
1. 严格使用标准conftest.py全局配置文件，文件名不允许修改，无需手动导入固件；
2. 全局客户端http_client、全局登录token必须使用 session作用域，整个项目只执行一次，实现全程复用；
3. 临时测试数据（订单号、身份证号等）必须使用 function作用域Fixture，单条用例独立生效，杜绝用例互相影响；
4. 所有Fixture必须用Yield分割，上方前置准备、传参，下方后置自动清理数据，哪怕用例报错也强制执行清理逻辑，彻底清除数据库脏数据。

【强制规范2：代码精简去冗余】
1. 禁止出现任何global全局变量传参，所有依赖通过Fixture自动注入、用例return传参实现；
2. 测试脚本禁止重复写HttpClient初始化、重复写登录逻辑，全部复用conftest全局固件；
3. 统一管理BASE_URL、账号密码等常量，杜绝硬编码。

【强制规范3：用例标准】
1. 【修改点】所有测试用例必须写在同一个测试类中（例如：class TestBusinessFlow），类名体现业务含义，禁止拆分为多个测试类；
2. 用例方法使用pytest.mark.run排序，逻辑流程闭环；
3. 使用时间戳生成动态测试数据，避免接口重复报错；
4. 完善状态码、核心字段非空断言，增加日志输出，代码可读性强；
5. 支持失败重跑、简短报错输出，适配pytest.main运行配置。

【我的业务场景】：__http://localhost:8000/docs#/_____（登陆，订单创建、订单修改、订单查询、订单删除就写这4个用例）
测试用例的代码生成在D:\xxxxx\test_cases中
【需要生成内容】：1. 对应自定义Fixture固件（如需）；2. 完整可运行test_xxx测试脚本；3. 代码逐行极简注释
登陆不要放在用例中，要放在conftest.py中
```
**2.** 生成方式2
```                                                                                        
请帮我生成符合以下要求的Pytest接口自动化测试代码：                                                                                                                                                      【项目信息】                                                                                                           
  - 项目路径：D:\xxxxx\test_case\test_order.py
  - API基础地址：http://localhost:8000/api/v1
  - 测试脚本存放目录：xxx/test_case/
  - conftest存放目录：xxx/  (项目根目录)

  【强制规范】
  1. conftest.py放在项目根目录
  2. session级：http客户端、登录token
  3. function级：临时测试数据（订单号、身份证号等），用完自动清理
  4. 所有Fixture用yield分割，前置准备+后置清理
  5. 测试类封装：所有用例写在一个类中
  6. 用pytest.mark.run(order=N)控制执行顺序

  【业务场景】(列出具体接口)
  - 登陆
  - 订单创建 POST /orders/
  - 订单查询 GET /orders/
  - 订单修改 PUT /orders/{id}
  - 订单删除 DELETE /orders/{id}

  【测试数据要求】
  - 使用微秒级时间戳生成唯一数据
  - 格式：STU{int(time.time()*1000000)} 避免重复

  【需要生成内容】
  1. conftest.py（全局固件）
  2. test_xxx.py（测试脚本）
  3. 代码加中文注释
```
**3.** 代码审核

```
请帮我审核并优化下方的Pytest自动化测试代码，严格按照【Pytest Conftestxxxx标准】逐项排查，列出所有问题、错误原因、优化方案，输出最终修正后的完整可运行代码：
【审核核心维度（必须全覆盖）】
1. 固件规范性：检查conftest文件名、导入规则、作用域使用是否正确（登录/客户端是否session、测试数据是否function）；
2. Yield逻辑：检查前后置分离是否正确，是否实现用例前创建数据、用例后自动清理，报错是否可兜底清理；
3. 代码冗余问题：排查是否存在多余全局变量、重复初始化客户端、重复登录代码；
【审核输出要求】
1. 逐条列出代码问题（标注行数+错误知识点）；
2. 对应本节课Fixture、Conftest知识点讲解错误原因；
3. 输出优化后的完整无BUG代码；
```
## 测试报告
**1.** 脚本生成提示词
帮我把xx接口文档上的xx接口，生成符合pytest规则的用例，用例的要求，需要加上xx
```
【角色】
你是一位资深接口自动化测试工程师，擅长编写企业级自动化测试用例。

【项目背景】
我们的接口自动化测试项目基于 Python + Pytest + Requests + Allure。

【项目规范】
1. conftest.py 规范：
   - session 级 fixture：http_client（全局HTTP客户端）、login_token（全局登录Token）
   - function 级 fixture：temp_order（临时订单，自动创建+清理）
   - 所有 fixture 都使用 with allure.step() 添加步骤记录
   - 使用 allure.attach() 记录请求/响应数据
2. HTTP 客户端：使用 HttpClient 类，base_url = "http://localhost:8000/api/v1"
3. 无全局变量原则：
   - 禁止使用 global 声明变量
   - 测试数据通过 fixture 参数传递
   - 跨测试共享数据通过 conftest.py 中的 session 级 fixture
4. 自动清脏数据：
   - 所有测试数据通过 function 级 fixture 创建
   - fixture 的 teardown 阶段自动清理数据
   - 使用 try-except 确保清理执行
5. Allure 注解规范：
   - @allure.epic：项目级标识
   - @allure.feature：功能模块
   - @allure.story：具体场景
   - @allure.title：用例标题
   - @allure.description：用例描述
   - @allure.severity：严重级别（BLOCKER/CRITICAL/NORMAL/MINOR/TRIVIAL）
   - @allure.step：测试步骤（使用 with allure.step()）
【任务】
 请生成xxxx模块的测试用例，每个接口生成1-2个测试场景：
  1. 创建订单-成功
  2. 查询订单列表
  3. 查询订单详情（按ID）
  4. 修改订单-成功
  5. 删除订单-成功
  生成在D:\xxxxx\test_cases 这个文件夹中
```

**2.** 代码审核

```
1. 每个测试方法都要：
   - 添加完整的 Allure 注解
   - 使用 with allure.step() 拆分测试步骤
   - 使用 allure.attach() 记录关键数据
   - 编写清晰的 assert 断言

4. 代码风格：
   - 类名：Test[模块名]
   - 方法名：test_[操作]_[场景]
   - 添加中文注释
【输出格式】
请输出完整的 Python 测试文件代码。
```