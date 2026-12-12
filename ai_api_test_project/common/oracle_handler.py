# Oracle 数据库操作工具类 - 单连接模式
# 基于 oracledb (Thin) 封装，提供基础的增删改查操作。

import logging
from typing import Any, Optional

import oracledb


logger = logging.getLogger(__name__)


class OracHandle:
    # Oracle 数据库操作工具类（单连接模式）

    def __init__(
        self,
        host: str,
        port: int,
        user: str,
        password: str,
        service_name: str = "",
    ) -> None:
        # 构造函数 - 建立 Oracle 连接
        self.host: str = host
        self.port: int = port
        self.user: str = user
        self.password: str = password
        self.service_name: str = service_name

        # 拼接 DSN：host:port/service_name
        if service_name:
            dsn = f"{host}:{port}/{service_name}"
        else:
            dsn = f"{host}:{port}/"
        # oracle Thin 模式默认使用 UTF-8，无需显式指定字符集参数

        try:
            self.connection = oracledb.connect(
                user=user,
                password=password,
                dsn=dsn,
                timeout=30,
            )
            logger.info(f"Oracle 连接成功 [{host}:{port}/{service_name}]")
        except Exception as e:
            logger.error(f"Oracle 连接失败 [{host}:{port}]: {e}")
            raise

    # 执行方法
    def _get_cursor(self) -> oracledb.Cursor:
        # 获取游标并配置为返回 dict 格式
        cursor = self.connection.cursor()
        return cursor

    def execute(
        self, sql: str, params: Optional[dict] = None
    ) -> int:
        # 执行增删改 SQL，返回影响行数，失败自动回滚
        logger.info(f"执行 SQL: {sql} | 参数: {params}")
        cursor = self._get_cursor()
        try:
            affected: int = cursor.execute(sql, params or {})
            self.connection.commit()
            logger.info(f"执行成功，影响行数: {affected}")
            return affected
        except Exception as e:
            self.connection.rollback()
            logger.error(f"执行失败，已回滚: {e}")
            raise
        finally:
            cursor.close()

    # 查询方法
    def fetch_one(
        self, sql: str, params: Optional[dict] = None
    ) -> Optional[dict[str, Any]]:
        # 单行查询，返回第一条记录的 dict，无结果返回 None
        logger.info(f"单行查询 SQL: {sql} | 参数: {params}")
        cursor = self._get_cursor()
        try:
            cursor.execute(sql, params or {})
            row = cursor.fetchone()
            if row is None:
                logger.info("单行查询无结果")
                return None
            # 将行转为字典
            columns = [desc[0] for desc in cursor.description]
            result: dict[str, Any] = dict(zip(columns, row))
            logger.info("单行查询返回 1 条记录")
            return result
        except Exception as e:
            logger.error(f"单行查询失败: {e}")
            raise
        finally:
            cursor.close()

    def fetch_all(
        self, sql: str, params: Optional[dict] = None
    ) -> list[dict[str, Any]]:
        # 多行查询，返回 list[dict]
        logger.info(f"多行查询 SQL: {sql} | 参数: {params}")
        cursor = self._get_cursor()
        try:
            cursor.execute(sql, params or {})
            columns = [desc[0] for desc in cursor.description]
            rows: list[tuple] = cursor.fetchall()
            results: list[dict[str, Any]] = [dict(zip(columns, r)) for r in rows]
            logger.info(f"多行查询返回 {len(results)} 条记录")
            return results
        except Exception as e:
            logger.error(f"多行查询失败: {e}")
            raise
        finally:
            cursor.close()

    # 事务管理
    def commit(self) -> None:
        # 显式提交事务
        self.connection.commit()
        logger.info("事务提交成功")

    def rollback(self) -> None:
        # 显式回滚事务
        self.connection.rollback()
        logger.info("事务回滚")

    # 连接检查
    def is_connected(self) -> bool:
        # 检查数据库连接是否正常
        try:
            self.connection.ping()
            return True
        except Exception:
            return False

    # 资源管理
    def close(self) -> None:
        # 关闭数据库连接
        if hasattr(self, "connection") and self.connection:
            self.connection.close()
            logger.info("Oracle 连接已关闭")

    def __enter__(self) -> "OracHandle":
        return self

    def __exit__(self, *args: Any) -> None:
        self.close()
