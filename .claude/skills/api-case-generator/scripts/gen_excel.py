#!/usr/bin/env python3
"""
根据中间 JSON 数据生成 Excel 测试用例文件。

每个接口单独一个 Sheet，依据 interface_key 分组区分。

使用方法:
    python gen_excel.py <input_json> <output_excel>

参数:
    input_json:   中间 JSON 数据文件路径（由 skill 生成）
    output_excel: 输出的 Excel 文件路径

JSON 数据格式:
{
    "project_name": "项目名称",
    "interfaces": {
        "<interface_key>": {
            "interface_name": "接口名称",
            "cases": [
                {
                    "case_id": "用例编号（32位hex）",
                    "title": "测试标题",
                    "prerequisite": "前置条件",
                    "priority": "P0/P1/P2/P3",
                    "url": "请求URL",
                    "method": "GET/POST/PUT/DELETE",
                    "headers": "请求头（多行文本）",
                    "url_params": "URL参数（多行文本）",
                    "body_params": "请求体参数（JSON或文本）",
                    "expected_result": "预期结果（多行文本）"
                }
            ]
        }
    }
}

示例:
    python gen_excel.py output/api_cases.json output/接口测试用例.xlsx
"""

import sys
import json
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side


# Excel 列定义
COLUMNS = [
    {"key": "interface_key", "header": "接口Key", "width": 15},
    {"key": "case_id", "header": "用例编号", "width": 36},
    {"key": "title", "header": "测试标题", "width": 30},
    {"key": "prerequisite", "header": "前置条件", "width": 25},
    {"key": "priority", "header": "优先级", "width": 10},
    {"key": "url", "header": "请求URL", "width": 35},
    {"key": "method", "header": "请求方法", "width": 10},
    {"key": "headers", "header": "请求头", "width": 25},
    {"key": "url_params", "header": "URL参数", "width": 20},
    {"key": "body_params", "header": "请求体参数", "width": 30},
    {"key": "expected_result", "header": "预期结果", "width": 35},
]

# 样式定义
HEADER_FILL = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
HEADER_FONT = Font(name="微软雅黑", size=10, bold=True, color="FFFFFF")
CELL_FONT = Font(name="微软雅黑", size=10)
WRAP_ALIGNMENT = Alignment(wrap_text=True, vertical="top")
THIN_BORDER = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin"),
)


def load_json(input_path: str) -> dict:
    """加载并解析 JSON 文件"""
    with open(input_path, "r", encoding="utf-8") as f:
        return json.load(f)


def create_sheet_from_interface(
    wb: Workbook, interface_key: str, interface_data: dict
) -> None:
    """为单个接口创建一个 Sheet"""
    ws = wb.create_sheet(title=interface_key[:31])  # Excel sheet名称最大31字符

    # 写入表头
    for col_idx, col_def in enumerate(COLUMNS, 1):
        cell = ws.cell(row=1, column=col_idx, value=col_def["header"])
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(horizontal="center", wrap_text=True, vertical="center")
        ws.column_dimensions[chr(64 + col_idx) if col_idx <= 26 else chr(64 + col_idx - 26)].width = col_def["width"]
        cell.border = THIN_BORDER

    # 写入数据行
    cases = interface_data.get("cases", [])
    for row_idx, case in enumerate(cases, 2):
        for col_idx, col_def in enumerate(COLUMNS, 1):
            value = case.get(col_def["key"], "")
            cell = ws.cell(row=row_idx, column=col_idx, value=value)
            cell.font = CELL_FONT
            cell.alignment = WRAP_ALIGNMENT
            cell.border = THIN_BORDER


def generate_excel(data: dict, output_path: str) -> None:
    """生成 Excel 文件"""
    wb = Workbook()
    # 删除默认创建的 sheet
    default_sheet = wb.active
    wb.remove(default_sheet)

    interfaces = data.get("interfaces", {})
    for interface_key, interface_data in interfaces.items():
        create_sheet_from_interface(wb, interface_key, interface_data)

    wb.save(output_path)
    print(f"Excel 文件已生成: {output_path}")
    print(f"共生成 {len(interfaces)} 个 Sheet")


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)

    input_json = sys.argv[1]
    output_excel = sys.argv[2]

    try:
        data = load_json(input_json)
        generate_excel(data, output_excel)
    except FileNotFoundError:
        print(f"错误: 文件不存在 - {input_json}")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"错误: JSON 格式解析失败 - {e}")
        sys.exit(1)
    except Exception as e:
        print(f"错误: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
