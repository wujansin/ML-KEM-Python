# ML-KEM Python

這是一個簡單的 ML-KEM (Kyber) 範例專案，提供 keygen / encap / decap 三個指令。底層可使用 `pqcrypto` 或 `liboqs-python` 實作。

## 需求

- Python 3.8+
- 其中一個套件：
  - `pqcrypto` (建議)
  - `liboqs-python`

安裝範例：

```bash
pip install -r requirements.txt
```

如果要使用 `liboqs-python`，請改用：

```bash
pip install liboqs-python
```

## 使用方式

### 1) 產生金鑰

```bash
python keygen.py 1
```

輸出：
- `pub_key.txt`
- `sec_key.txt`

### 2) 產生密文與共享密鑰

```bash
python encap.py 1 pub_key.txt
```

輸出：
- `ct.txt`
- `sm.txt`

### 3) 解封裝取得共享密鑰

```bash
python decap.py 1 sec_key.txt ct.txt
```

輸出：
- `ss.txt`

## 參數說明

`mode` 對應：
- `1` -> ML-KEM-512
- `2` -> ML-KEM-768
- `3` -> ML-KEM-1024

## 注意事項

- 所有輸出檔案內容皆為十六進位字串 (大寫)。
- 若 `pqcrypto` 與 `liboqs-python` 皆未安裝，會出現載入錯誤。

## 檔案說明

- `keygen.py`：產生公私鑰
- `encap.py`：使用公鑰封裝
- `decap.py`：使用私鑰解封裝
- `ml_kem_utils.py`：共用工具與 KEM 封裝
