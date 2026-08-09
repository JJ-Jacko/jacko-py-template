"""Database operations"""

import functools

from sqlalchemy.engine import Engine
from sqlalchemy.exc import OperationalError
from sqlmodel import Session

from jacko_py_template.datas import Job
from jacko_py_template.types import UNSET
from jacko_py_template.other import get_fields_setted
from jacko_py_template.waiting import Waiting


def _db_retry(func):
    """Decorator for retrying database operations in case of disconnection 修饰访问数据库的函数断联后尝试重连

    Raises:
        Exception: Raised when multiple attempts to reconnect fail 多次尝试重连都无法连上
    """
    
    @functools.wraps(func)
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
            name: str = UNSET,
            address: str = UNSET
    ):
        payload = {
            "name": name,
            "address": address
        }
        updates = get_fields_setted(payload)

        with Session(self.engine) as s:
            job = s.get(Job, order)
            if job:
                for field, value in updates.items():
                    setattr(job, field, value)
            else:
                s.add(Job(order=order, **updates))
            
            s.commit()