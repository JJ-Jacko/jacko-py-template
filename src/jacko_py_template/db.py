"""Database operations"""

import functools
import itertools
import time

import sqlalchemy
from sqlalchemy.engine import Engine
from sqlmodel import Session

from jacko_py_template.datas import Job
from jacko_py_template.exceptions import DatabaseReadOnlyError
from jacko_py_template.types import UNSET
from jacko_py_template.other import get_fields_setted


__all__ = [
    "DB",
]


def db_retry(func):
    """
    Decorator for retrying database operations in case of disconnection.
    修饰访问数据库的函数断联后尝试重连

    Raises:
        Exception: Raised when multiple attempts to reconnect fail.
        多次尝试重连都无法连上
    """
    
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        for attempt in itertools.count(0):
            if attempt > 10:
                raise Exception("Database connection failed after multiple retries")
            
            try:
                result = func(*args, **kwargs)
            except sqlalchemy.exc.OperationalError as e:
                if "attempt to write a readonly database" in str(e):
                    raise DatabaseReadOnlyError
                
                time.sleep(3)
                continue
            
            break
        
        return result

    return wrapper


class DB:
    engine: Engine
    
    def __init__(self, engine: Engine):
        self.engine = engine
    
    # Example
    @db_retry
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