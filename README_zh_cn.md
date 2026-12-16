# Jacko 自用 Python 项目模板

**Languages:** [English](README.md) | [繁體中文](README_zh_hk.md)

## 📋 描述
Python 是一个具有很大历史包袱的语言，且现在官方并没有个现代化的模板规范，导致在使用过程中会遇到各种各样的问题。
这个项目是我个人使用的 Python 项目模板，我将会往里面加入自己的封装以便之后可以快速搭建一个 Python 项目。

## 📁 文件结构
```
jacko-py-template/
├── src/jacko_py_template/  # 项目主要代码
|   ├── cli/                # 入口
|   |
|   ├── context.py          # 初始化共享内容
|   ├── datas.py            # Dataclass 类
|   ├── dicts.py            # TypeDict 类
|   ├── exceptions.py       # 异常类
|   ├── types.py            # 通用的类型注解
|   |
|   ├── env.py              # 环境相关
|   ├── inputing.py         # 输入相关
|   ├── log.py              # 日志相关
|   ├── waiting.py          # 等待相关
|   |
|   ├── db.py               # 数据库相关
|   ├── web.py              # 网络请求相关
|   |
|   └── other.py            # 其他库
├── test/                   # 项目测试代码
├── logs/                   # 运行日志
├── pyproject.toml          # Python 项目配置
├── .vscode/launch.json     # VSCode 配置
├── .gitignore              # Git 排除项
└── README.md               # 项目自述文件
```

## 🚀 使用方法
### 激活环境
```sh
uv sync
```
* Linux
    ```sh
    source .venv/bin/activate
    ```
* Windows
    ```sh
    .\.venv\Scripts\activate
    ```

### 运行
以下命令的创建可以在 `pyproject.toml` 文件中实现
```sh
run-test
```
