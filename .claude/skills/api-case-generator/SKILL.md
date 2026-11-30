---
name: api-case-generator
description: 根据 API 接口文档自动生成结构化测试用例。当用户提供接口文档（Markdown/文本）、需要生成接口测试用例、或提到 API 测试、接口测试场景时触发。支持生成 Markdown 格式用例文件和 Excel 批量导出。
---

# API 接口测试用例生成技能

根据用户提供的 API 接口文档，自动生成标准化的接口测试用例。

## 工作流程

### 步骤 1：获取接口文档

向用户提问："请提供需要生成测试用例的接口文档（可复制粘贴 Markdown 内容或上传文件）。"

从文档中提取以下信息：
- 接口名称
- 请求方法（GET/POST/PUT/DELETE）
- 请求路径
- 请求参数（URL参数、请求头、请求体）
- 响应结构
- 业务规则

### 步骤 2：生成中间 JSON 数据

按照以下格式生成中间数据，保存到 `{输出目录}/api_cases.json`：

```json
{
  "project_name": "项目名称",
  "interfaces": {
    "<interface_key>": {
      "interface_name": "接口名称",
      "cases": [
        {
          "case_id": "32位hex用例编号",
          "title": "接口名-场景名称",
          "prerequisite": "前置条件",
          "priority": "P0/P1/P2/P3",
          "url": "请求URL",
          "method": "GET/POST/PUT/DELETE",
          "headers": "请求头（多行文本）",
          "url_params": "URL参数（多行文本）",
          "body_params": "请求体参数",
          "expected_result": "预期结果（多行文本）"
        }
      ]
    }
  }
}
```

**用例编号生成规则**：使用 `uuid.uuid4().hex` 生成 32 位无横杠 hex 字符串。

### 步骤 3：为每个接口生成 Markdown 文件

参考 `references/MD输出模板.md`，为每个接口生成独立的 Markdown 用例文件。

文件命名：`<接口名>_测试用例.md`

### 步骤 4：生成 Excel 文件

执行以下命令生成 Excel：

```bash
python scripts/gen_excel.py {输出目录}/api_cases.json {输出目录}/<项目名>_测试用例.xlsx
```

Excel 规则：
- 每个接口单独一个 Sheet
- Sheet 名称为 `interface_key`
- 列格式说明见 `references/Excel列格式说明.md`

## 输出目录结构

```
{输出目录}/
├── api_cases.json              # 中间 JSON 数据
├── <项目名>_测试用例.xlsx       # Excel 导出文件
└── <接口名>_测试用例.md         # Markdown 用例文件（每个接口一个）
```

## 测试点设计规范

参考 `references/测试点设计规范.md`，涵盖：
- 场景覆盖（正常/异常/边界）
- 优先级定义
- 断言规范
- 动态测试数据占位符规则

## 依赖

- Python 3.9+
- openpyxl 库（用于 Excel 生成）

安装命令：
```bash
pip install openpyxl
```
