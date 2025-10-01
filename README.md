# Crypto Price API

Простой веб-сервис на Flask для получения текущей цены криптовалют через CoinGecko API.

## Установка

```bash
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Запуск

```bash
python run.py
```

Пример запроса: [http://localhost:5001/price/bitcoin](http://localhost:5001/price/bitcoin)

## Тесты

```bash
pytest
```
