# jacko 自用 Python 项目模板

## 📁 文件结构
```
jacko_py_template/
├── src/jacko_py_template/  # 项目主要代码
|   ├── libs/
|   |   ├── db.py           # 数据库相关
|   |   ├── web.py          # 网络请求相关
|   |   |
|   |   ├── dicts.py        # TypeDict 类
|   |   ├── datas.py        # Dataclass 类
|   |   ├── exceptions.py   # 异常类
|   |   |
|   |   ├── env.py          # 环境相关
|   |   ├── inputing.py     # 输入相关
|   |   ├── log.py          # 日志相关
|   |   ├── waiting.py      # 等待相关
|   |   |
|   |   └── other.py        # 其他库
|   |
|   └── cli.py              # 命令行入口
├── test/                   # 项目测试代码
├── logs/                   # 运行日志
├── pyproject.toml          # Python 项目配置
├── .vscode/launch.json     # VSCode 配置
├── .gitignore              # Git 排除项
└── README.md               # 项目自述文件
```

## 🚀 使用方法
激活环境
### Linux
```sh
source .venv/bin/activate
```
### Windows
```sh
.\.venv\Scripts\activate
```

初始化项目
```sh
pip install -e .
```

导出 whl 包
```sh
pip install build
```
```sh
python -m build
```