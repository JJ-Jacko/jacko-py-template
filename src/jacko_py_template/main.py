from jacko_py_template.libs.db import DB
from jacko_py_template.libs.env import get_engine
from jacko_py_template.libs.env import init_database
from jacko_py_template.libs.log import get_logger


engine = get_engine()
init_database(engine)
db = DB(engine)

def search():
    logger = get_logger("search")
    
    pass


def fill():
    logger = get_logger("fill")
    
    pass


if __name__ == "__main__":
    # search()
    # fill()
    pass