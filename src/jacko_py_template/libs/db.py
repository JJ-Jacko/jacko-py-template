"""Database operations"""

from typing import Dict

from sqlalchemy.engine import Engine
from sqlalchemy.exc import OperationalError
from sqlmodel import Session

from jacko_py_template.libs.datas import Job
from jacko_py_template.libs.waiting import Waiting


_UNSET = object()


def _get_fields_setted(payload: Dict[str, any]):
    """Get the fields that have been set in the payload 获取已设置的字段

    Args:
        payload: The payload containing the fields 包含字段的有效负载

    Returns:
        A dictionary containing only the fields that have been set 仅包含已设置字段的字典
    """
    
    return {
        k: v
        for k, v in payload.items()
        if v is not _UNSET
    }


def _db_retry(func: callable):
    """Decorator for retrying database operations in case of disconnection 修饰访问数据库的函数断联后尝试重连

    Args:
        func (callable): The function that accesses the database 访问数据库的函数
    Raises:
        Exception: Raised when multiple attempts to reconnect fail 多次尝试重连都无法连上
    """
    
    def wrapper(*args, **kwargs):
        count_retry = 0
        while True:
            if count_retry > 10:
                raise Exception("Database connection failed after multiple retries")
            try:
                result = func(*args, **kwargs)
            except OperationalError:
                count_retry += 1
                Waiting.normal(10, "Reconnect in [n]s")
                continue
            break
        return result
    
    return wrapper


class DB:
    engine: Engine
    
    def __init__(self, engine: Engine):
        self.engine = engine
    
    # Example
    @_db_retry
    def save_job(
            self,
            order: str,
            name: str = _UNSET,
            address: str = _UNSET
    ):
        payload = {
            "name": name,
            "address": address
        }
        updates = _get_fields_setted(payload)

        with Session(self.engine) as s:
            job = s.get(Job, order)
            if job:
                for field, value in updates.items():
                    setattr(job, field, value)
            else:
                s.add(Job(order=order, **updates))
            
            s.commit()