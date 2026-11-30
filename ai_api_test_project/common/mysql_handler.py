"""
MySQL 操作工具类 - 单连接模式

基于 pymysql 封装，提供基础的增删改查操作。
"""

import logging
from typing import Any, Optional

import pymysql


logger = logging.getLogger(__name__)


class MySQLHandler:
    """MySQL 数据库操作工具类（单连接模式）"""

    def __init__(
        self,
        host: str,
        user: str,
        password: str,
        database: str = "",
        port: int = 3306,
        charset: str = "utf8mb4",
    ) -> None:
        """
        初始化数据库连接

        :param host:     数据库地址
        :param user:     用户名
        :param password: 密码
        :param database: 数据库名（可选）
        :param port:     端口号，默认 3306
        :param charset:  字符集，默认 utf8mb4
        """
        self.host: str = host
        self.user: str = user
        self.password: str = password
        self.database: str = database
        self.port: int = port
        self.charset: str = charset

        # 建立连接
        try:
            self.conn = pymysql.connect(
                host=self.host,
                port=self.port,
                user=self.user,
                password=self.password,
                database=self.database if self.database else None,
                charset=self.charset,
                cursorclass=pymysql.cursors.DictCursor,
                connect_timeout=15,
            )
            db_name = self.database if self.database else "(无)"
            logger.info(
                f"数据库连接成功 [{self.host}:{self.port}/{db_name}]"
            )
        except Exception as e:
            logger.error(f"数据库连接失败 [{self.host}:{self.port}]: {e}")
            raise

    # 执行方法
    def execute(
        self, sql: str, params: Optional[tuple] = None
    ) -> int:
        """
        执行增删改 SQL，返回影响行数，失败自动回滚

        :param sql:      SQL 语句（使用 %s 占位符）
        :param params:   参数元组
        :return:         影响行数
        """
        logger.info(f"执行 SQL: {sql} | 参数: {params}")
        cursor = self.conn.cursor()
        try:
            affected: int = cursor.execute(sql, params or ())
            self.conn.commit()
            logger.info(f"执行成功，影响行数: {affected}")
            return affected
        except Exception as e:
            self.conn.rollback()
            logger.error(f"执行失败，已回滚: {e}")
            raise
        finally:
            cursor.close()

    # 查询方法
    def fetch_one(
        self, sql: str, params: Optional[tuple] = None
    ) -> Optional[dict[str, Any]]:
        """
        单行查询，返回第一条记录的 dict，无结果返回 None

        :param sql:   SQL 语句（使用 %s 占位符）
        :param params: 参数元组
        :return: {'id': 1, 'name': 'test'} 或 None
        """
        logger.info(f"单行查询 SQL: {sql} | 参数: {params}")
        cursor = self.conn.cursor()
        try:
            cursor.execute(sql, params or ())
            result: Optional[dict[str, Any]] = cursor.fetchone()
            if result:
                logger.info("单行查询返回 1 条记录")
            else:
                logger.info("单行查询无结果")
            return result
        except Exception as e:
            logger.error(f"单行查询失败: {e}")
            raise
        finally:
            cursor.close()

    def fetch_all(
        self, sql: str, params: Optional[tuple] = None
    ) -> list[dict[str, Any]]:
        """
        多行查询，返回 list[dict]

        :param sql:   SQL 语句（使用 %s 占位符）
        :param params: 参数元组
        :return: [{'id': 1, 'name': 'test'}, ...]
        """
        logger.info(f"多行查询 SQL: {sql} | 参数: {params}")
        cursor = self.conn.cursor()
        try:
            cursor.execute(sql, params or ())
            results: list[dict[str, Any]] = cursor.fetchall()
            logger.info(f"多行查询返回 {len(results)} 条记录")
            return results
        except Exception as e:
            logger.error(f"多行查询失败: {e}")
            raise
        finally:
            cursor.close()

    # 资源管理
    def close(self) -> None:
        """关闭数据库连接"""
        self.conn.close()
        logger.info("数据库连接已关闭")
