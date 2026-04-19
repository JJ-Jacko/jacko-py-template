from typing import Dict

from sqlalchemy.engine import Engine
from sqlalchemy.exc import OperationalError

from jacko_py_template.libs.waiting import Waiting


_UNSET = object()


def _get_fields_setted(payload: Dict[str, any]):
    return {
        k: v
        for k, v in payload.items()
        if v is not _UNSET
    }


def _db_retry(func: callable):
    """修饰访问数据库的函数断联后尝试重连

    Args:
        func (callable): 访问数据库的函数
    Raises:
        Exception: 多次尝试重连都无法连上
    """
    
    def wrapper(*args, **kwargs):
        count_retry = 0
        while True:
            if count_retry > 10:
                raise Exception("数据库连接异常")
            try:
                result = func(*args, **kwargs)
            except OperationalError:
                count_retry += 1
                Waiting.normal(10, "[n]s 后尝试重连")
                continue
            break
        return result
    
    return wrapper


class DB:
    engine: Engine
    
    def __init__(self, engine: Engine):
        self.engine = engine
    
    