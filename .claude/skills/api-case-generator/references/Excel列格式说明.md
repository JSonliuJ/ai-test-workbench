# Excel 列格式说明

本文档定义 Excel 输出文件的列格式。详细模板和生成规范请参考 `MD输出模板.md` 和 `测试点设计规范.md`。

## 列定义

| 列名 | 说明 | 对应 Markdown 内容 | 示例 |
| :--- | :--- | :--- | :--- |
| 接口Key | 关联接口的唯一标识 | frontmatter `interface_key` | `loginUser` |
| 用例编号 | 唯一标识（32位hex） | 用例信息表 → 用例编号 | `a1b2c3d4e5f6789012345678abcdef01` |
| 测试标题 | 接口名-场景名称 | 用例信息表 → 测试标题 | `登录接口-正确账号密码登录` |
| 前置条件 | 执行前需满足的条件 | 用例信息表 → 前置条件 | `数据库中存在账号 test01 / 密码 123456` |
| 优先级 | P0/P1/P2/P3 | 用例信息表 → 优先级 | `P1` |
| 请求URL | 完整URL（可使用占位符） | 请求信息表 → 请求URL | `{{base_url}}/api/v1/login` |
| 请求方法 | GET / POST / PUT / DELETE 等 | 请求信息表 → 请求方法 | `POST` |
| 请求头 | 格式：`参数名: 值`，多个用换行分隔 | 请求头表格 | `Content-Type: application/json`\n`Authorization: {{有效Token}}` |
| URL参数 | 格式：`参数名: 值`，多个换行 | URL参数表格 | `userId: {{用户ID}}`\n`page: 1` |
| 请求体参数 | 格式：`参数名: 值` 或 JSON 字符串 | 请求体参数表格 | `{"username":"{{正确账号}}","password":"{{正确密码}}"}` |
| 预期结果 | 包含：响应状态码、响应格式、业务断言（多条可换行） | 预期结果章节 | `响应状态码：200`\n`响应格式：JSON`\n`code 字段为 0`\n`data.token 不为空` |

## 示例行（Excel 中的一行数据）

| 接口Key | 用例编号 | 测试标题 | 前置条件 | 优先级 | 请求URL | 请求方法 | 请求头 | URL参数 | 请求体参数 | 预期结果 |
| :------ | :------- | :------- | :------- | :----- | :------ | :------- | :----- | :------ | :--------- | :------- |
| loginUser | a1b2c3d4e5f6789012345678abcdef01 | 登录接口-正确账号密码登录 | 数据库存在账号 test01 / 密码 123456 | P1 | {{base_url}}/api/login | POST | Content-Type: application/json | 无 | `{"username":"test01","password":"123456"}` | 响应状态码：200\n响应格式：JSON\ncode = 0\nmessage = success\ndata.token 存在且非空 |
