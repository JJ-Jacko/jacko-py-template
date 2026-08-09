"""Database operations"""

import functools
import itertools
import threading
import time
from pathlib import Path

import sqlalchemy
from sqlmodel import create_engine
from sqlmodel import Session

from jacko_py_template.datas import Job
from jacko_py_template.exceptions import DatabaseReadOnlyError
from jacko_py_template.types import UNSET
from jacko_py_template.other import get_fields_setted


__all__ = [
    "DB",
    "DBMT",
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


def thread_lock(func):
    @functools.wraps(func)
    def wrapper(self: "DB", *args, **kwargs):
        with self.lock:
            result = func(self, *args, **kwargs)
        return result
    return wrapper


class DB:
    engine: sqlalchemy.Engine
    
    def __init__(
            self,
            database_file: Path,
            *,
            read_only: bool
    ):
        """
        Args:
            read_only:
                If you only want to query data, set it True.
                Else you want to write data, set it False.

        Raises:
            FileNotFoundError: Database file does not exist when `read_only` set True.
        """
        
        if read_only:
            if not database_file.exists():
                raise FileNotFoundError((
                    f"Database file {database_file} does not exist."
                    "Can not open in read-only mode"
                ))
            
            engine = create_engine(f"sqlite:///file:{database_file}?mode=ro&uri=true")
            self.engine = engine
        else:
            engine = create_engine(f"sqlite:///{database_file}")
            self.engine = engine
            
            if not database_file.exists():
                self.__create_database()
    
    @db_retry
    def __create_database(self):
        Job.metadata.create_all(self.engine)
    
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


class DBMT(DB):
    """Database Multi Thread Support"""

    lock: threading.Lock
    
    def __init__(
            self,
            database_file: Path,
            lock: threading.Lock,
            *,
            read_only: bool
    ):
        """
        Args:
            read_only:
                If you only want to query data, set it True.
                Else you want to write data, set it False.

        Raises:
            FileNotFoundError: Database file does not exist when `read_only` set True.
        """
        
        super().__init__(database_file, read_only=read_only)
        self.lock = lock
    
    @thread_lock
    def save_job(self, order, name = UNSET, address = UNSET):
        return super().save_job(order, name, address)
