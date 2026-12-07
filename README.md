# pairwise-multiaccount-switch

## 领域

应用开发

## 主题

多账户切换与隔离

## 说明

数据按分区、缓存按清理、登出按单账户。

## 目录

- `desktop/__init__.py`
- `desktop/multiaccount.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_multiaccount.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
