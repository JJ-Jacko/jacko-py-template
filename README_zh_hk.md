# Jacko 自用 Python 專案模板

**Languages:** [English](README.md) | [简体中文](README_zh_cn.md)

## 📋 描述
Python 是一個具有很大歷史包袱的語言，且現在官方並沒有一個現代化的模板規範，導致在使用過程中會遇到各種各樣的問題。
這個專案是我個人使用的 Python 專案模板，我將會往裡面加入自己的封裝，以便之後可以快速搭建一個 Python 專案。

## 📁 文件結構
```
jacko-py-template/
├── src/jacko_py_template/  # 專案主要程式碼
|   ├── cli/                # 入口
|   |
|   ├── context.py          # 初始化共享内容
|   ├── datas.py            # Dataclass 類
|   ├── dicts.py            # TypeDict 類
|   ├── exceptions.py       # 異常類
|   ├── types.py            # 通用的類型注解
|   |
|   ├── env.py              # 環境相關
|   ├── inputing.py         # 輸入相關
|   ├── log.py              # 日誌相關
|   ├── waiting.py          # 等待相關
|   |
|   ├── db.py               # 資料庫相關
|   ├── web.py              # 網路請求相關
|   |
|   └── other.py            # 其他函式庫
├── test/                   # 專案測試程式碼
├── logs/                   # 執行日誌
├── pyproject.toml          # Python 專案設定
├── .vscode/launch.json     # VSCode 設定
├── .gitignore              # Git 排除項
└── README.md               # 專案說明文件
```

## 🚀 使用方式
### 啟用環境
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

### 執行
以下命令可在 `pyproject.toml` 檔案中建立
```sh
run-test
```
