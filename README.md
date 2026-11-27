# YouTube MCP

Учебный FastMCP: 2 инструмента, 1 промпт и 2 ресурса.
Без авторизации и БД; данные в памяти, начальный `video_id=1`.

Установи [uv](https://docs.astral.sh/uv/getting-started/installation/).
Python 3.13 и зависимости uv подготовит при запуске:

```sh
uv run --no-project --python 3.13 --with fastmcp server_stdio.py
```

Или HTTP-вариант:

```sh
uv run --no-project --python 3.13 --with fastmcp server_http.py
```

Адрес для MCP Inspector: `http://127.0.0.1:8000/mcp`.
