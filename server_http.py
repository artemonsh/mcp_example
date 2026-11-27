"""Учебный YouTube MCP через HTTP. Данные хранятся в памяти."""

from fastmcp import FastMCP

mcp = FastMCP("Учебный YouTube")
videos = {1: {"title": "Что такое MCP", "published": False}}


# Инструменты
@mcp.tool
def rename_video(video_id: int, title: str) -> dict:
    """Переименовать видео."""
    videos[video_id]["title"] = title
    return videos[video_id]


@mcp.tool
def publish_video(video_id: int) -> dict:
    """Опубликовать видео."""
    videos[video_id]["published"] = True
    return videos[video_id]


# Ресурсы
@mcp.resource("youtube://videos")
def video_list() -> dict:
    """Список видео."""
    return videos


@mcp.resource("youtube://channel")
def channel() -> dict:
    """Информация о канале."""
    return {"name": "Учебный канал"}


# Промпты
@mcp.prompt
def description(title: str) -> str:
    """Подготовить описание видео."""
    return f"Напиши короткое описание для YouTube-видео «{title}»."


if __name__ == "__main__":
    mcp.run(transport="http", host="127.0.0.1", port=8000)
