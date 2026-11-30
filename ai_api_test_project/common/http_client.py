"""
HTTP 工具类 HttpClient

基于 requests.Session 实现会话保持，提供简洁的请求接口。
"""

import logging
from typing import Any, Optional

import requests


logger = logging.getLogger(__name__)


class HttpClient:
    """HTTP 客户端工具类"""

    def __init__(self, base_url: str = "", timeout: int = 15):
        self.base_url: str = base_url
        self.timeout: int = timeout
        self.session: requests.Session = requests.Session()

    # 请求头和 Cookie 管理
    def set_headers(self, headers: dict[str, str]) -> None:
        """设置默认请求头（合并到 Session）"""
        self.session.headers.update(headers)

    def get_headers(self) -> dict[str, str]:
        """获取当前请求头"""
        return dict(self.session.headers)

    def set_cookie(self, key: str, value: str) -> None:
        """添加 Cookie"""
        self.session.cookies.set(key, value)

    def get_cookie(self, key: str) -> Optional[str]:
        """获取指定 Cookie"""
        return self.session.cookies.get(key)

    # 核心方法
    def send(
        self, method: str = "GET", path: str = "", **kwargs
    ) -> requests.Response:
        """
        发送 HTTP 请求

        :param method: 请求方法 (GET/POST/PUT/DELETE...)
        :param path:   请求路径（与 base_url 直接拼接）
        :return:       response 对象
        """
        url = self.base_url + path
        kwargs.setdefault("timeout", self.timeout)

        logger.info(f"[{method}] {url}")

        try:
            response = self.session.request(method, url, **kwargs)
            status = response.status_code
            logger.info(f"响应状态码：{status}")
            response.raise_for_status()
            return response
        except requests.exceptions.HTTPError as e:
            logger.error(f"HTTP 错误 [{method}] {url}: {e}")
            raise
        except requests.exceptions.ConnectionError as e:
            logger.error(f"连接失败 [{method}] {url}: {e}")
            raise
        except requests.exceptions.Timeout as e:
            logger.error(f"请求超时 [{method}] {url}: {e}")
            raise
        except requests.exceptions.RequestException as e:
            logger.error(f"请求异常 [{method}] {url}: {e}")
            raise

    # 便捷方法
    def get(self, path: str = "", **kwargs) -> requests.Response:
        return self.send("GET", path, **kwargs)

    def post(self, path: str = "", **kwargs) -> requests.Response:
        return self.send("POST", path, **kwargs)

    def put(self, path: str = "", **kwargs) -> requests.Response:
        return self.send("PUT", path, **kwargs)

    def delete(self, path: str = "", **kwargs) -> requests.Response:
        return self.send("DELETE", path, **kwargs)

    # 资源管理
    def close(self) -> None:
        """关闭 Session"""
        if hasattr(self, "session") and self.session:
            self.session.close()
            logger.info("Session 已关闭")

    def __enter__(self) -> "HttpClient":
        return self

    def __exit__(self, *args: Any) -> None:
        self.close()
