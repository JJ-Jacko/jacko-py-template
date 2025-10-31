from jacko_py_template.libs.inputing import Input
from jacko_py_template.libs.waiting import Waiting


def main():
    print("Hello Jacko's Python template!!!")
    
    if Input.comfirmed("是否进入等待 5 秒(Yes|No): "):
        Waiting.normal(5)
    
    print("Done")


if __name__ == "__main__":
    main()