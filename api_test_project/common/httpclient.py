import requests
import logging

# 基础日志配置
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
log = logging.getLogger("HttpClient")


class HttpClient:
    """极简 HTTP 工具类"""

    def __init__(self, base_url: str, timeout: int = 15):
        """
        初始化 HTTP 客户端

        Args:
            base_url: 基础 URL 地址
            timeout: 请求超时时间（秒），默认 15 秒
        """
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()
        log.info(f"HttpClient 初始化完成，base_url={base_url}, timeout={timeout}s")

    def send(self, path: str, method: str = "get", **kwargs):
        """
        统一发送请求方法
        Args:
            path: 请求路径，直接拼接在 base_url 后
            method: 请求方法，默认 GET
            **kwargs: 其他 requests 参数（如 json, headers, params 等）
        Returns:
            requests.Response 对象
        """
        full_url = self.base_url + path
        log.info(f"发起请求：{method.upper()} {full_url}")
        try:
            resp = self.session.request(
                method.upper(),
                full_url,
                timeout=self.timeout,
                **kwargs
            )
            log.info(f"响应状态码：{resp.status_code}")
            return resp
        except requests.exceptions.Timeout:
            log.error(f"请求超时：{full_url}")
            raise
        except requests.exceptions.ConnectionException as err:
            log.error(f"{full_url}请求连接失败：{err}")
            raise
        except requests.exceptions.HTTPError as err:
            log.error(f"{full_url}请求错误：{err}")
            raise

    def get(self, path: str, **kwargs):
        """GET 请求便捷方法"""
        return self.send(path, method="get", **kwargs)

    def post(self, path: str, **kwargs):
        """POST 请求便捷方法"""
        return self.send(path, method="post", **kwargs)

    def delete(self, path: str, **kwargs):
        """DELETE 请求便捷方法"""
        return self.send(path, method="delete", **kwargs)

    def put(self, path: str, **kwargs):
        """PUT 请求便捷方法"""
        return self.send(path, method="put", **kwargs)