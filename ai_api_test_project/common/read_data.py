"""
依赖安装: pip install pyyaml
提供 read_yaml / read_json / read_ini 三个独立函数，分别读取 YAML、JSON、INI 配置文件。
所有函数均接受 str | pathlib.Path，无副作用，仅通过异常传递错误。
"""

import configparser
import json
import pathlib

import yaml


def read_yaml(path: str | pathlib.Path) -> dict:
    """使用 PyYAML 读取 YAML 文件并返回字典。"""
    p = pathlib.Path(path)
    content = p.read_text(encoding="utf-8")
    if not content.strip():
        return {}
    try:
        result = yaml.safe_load(content)
        return result if isinstance(result, dict) else {}
    except yaml.YAMLError as e:
        raise yaml.YAMLError(f"{p.name}: {e}") from e


def read_json(path: str | pathlib.Path) -> dict:
    """使用标准库 json 模块读取 JSON 文件并返回字典。"""
    p = pathlib.Path(path)
    content = p.read_text(encoding="utf-8")
    if not content.strip():
        return {}
    try:
        result = json.loads(content)
        return result if isinstance(result, dict) else {}
    except json.JSONDecodeError as e:
        raise json.JSONDecodeError(f"{p.name}: {e}", e.doc, e.pos)


def read_ini(path: str | pathlib.Path) -> dict:
    """使用 configparser 读取 INI 文件并返回 {section: {option: value}} 结构。"""
    p = pathlib.Path(path)
    cp = configparser.ConfigParser()
    try:
        cp.read(p, encoding="utf-8")
    except configparser.Error as e:
        raise configparser.Error(f"{p.name}: {e}") from e
    return {s: dict(cp[s]) for s in cp.sections()}


if __name__ == "__main__":
    config_dir = pathlib.Path(__file__).parent.parent / "config"
    yaml_path = config_dir / "config.yaml"
    json_path = config_dir / "config.json"
    ini_path = config_dir / "config.ini"

    print("=== YAML ===", read_yaml(yaml_path)["api"])
    print("=== JSON ===", read_json(json_path)["api"])
    print("=== INI  ===", read_ini(ini_path)["api"]) 
