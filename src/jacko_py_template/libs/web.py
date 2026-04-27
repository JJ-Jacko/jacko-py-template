"""Web operations"""

import requests

from jacko_py_template.libs.waiting import Waiting


def _web_retry(func: callable):
    """Decorator for retrying web operations in case of disconnection 修饰 Web 请求的函数断联后尝试重连

    Args:
        func (callable): The function that accesses the web Web 请求的函数
        
    Raises:
        Exception: Raised when multiple retry attempts fail 多次尝试重连都无法连上
    """
    
    def wrapper(*args, **kwargs):
        count_retry = 0
        while True:
            if count_retry > 10:
                raise Exception("Web connection failed after multiple retries")
            try:
                result = func(*args, **kwargs)
            except (
                requests.exceptions.ConnectionError,
                requests.exceptions.ReadTimeout
            ):
                count_retry += 1
                Waiting.normal(10, "Reconnect in [n]s")
                continue
            break
        return result
    
    return wrapper


class Web:
    s = requests.session()
    s.headers["User-Agent"] = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36 Edg/147.0.0.0"
    
    # example
    @classmethod
    @_web_retry
    def job_search(cls, page: int = 1):
        url = "https://examle.com/search"
        params = {
            "page": page
        }
        resp = cls.s.get(url, params=params)

        return resp