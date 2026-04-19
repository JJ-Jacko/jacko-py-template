# Jacko's Personal Python Project Template

**Languages:** [简中](README_zh_cn.md) | [繁中](README_zh_hk.md)

## 📋 Description
Python is a language with a long history and significant legacy issues, and there is currently no official modern template standard, which can lead to various problems during use.
This project is my personal Python project template, and I will add my own encapsulations to it so that I can quickly set up a Python project in the future.

## 📁 File Structure
```
jacko_py_template/
├── src/jacko_py_template/  # Main project code
|   ├── libs/
|   |   ├── db.py           # Database related
|   |   ├── web.py          # Network request related
|   |   |
|   |   ├── dicts.py        # TypeDict class
|   |   ├── datas.py        # Dataclass class
|   |   ├── exceptions.py   # Exception class
|   |   |
|   |   ├── env.py          # Environment related
|   |   ├── inputing.py     # Input related
|   |   ├── log.py          # Log related
|   |   ├── waiting.py      # Waiting related
|   |   |
|   |   └── other.py        # Other libraries
|   |
|   └── main.py             # Entry point
├── test/                   # Project test code
├── logs/                   # Runtime logs
├── pyproject.toml          # Python project configuration
├── .vscode/launch.json     # VSCode configuration
├── .gitignore              # Git ignore file
└── README.md               # Project README file
```

## 🚀 Usage
### Activate Environment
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

### Run
The following commands can be created in the `pyproject.toml` file
#### Search feature
```sh
run-search
```
#### fill feature
```sh
run-fill
```
