"""Environment operations"""

import ctypes

from sqlalchemy.engine import Engine
from sqlmodel import create_engine

from jacko_py_template.libs.datas import Job


def run_in_administrator():
    
    match ctypes.windll.shell32.IsUserAnAdmin():
        case 0:
            return False
        case 1:
            return True
        case _:
            raise Exception


def get_engine(file: str = "data.db"):
    
    return create_engine(f"sqlite:///{file}")


def init_database(engine: Engine):
    Job.metadata.create_all(engine)
    # ... other tables