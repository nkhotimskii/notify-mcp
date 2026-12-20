import httpx
import os

from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.exceptions import ToolError

mcp = FastMCP("notify-mcp")

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
if not TELEGRAM_TOKEN or TELEGRAM_CHAT_ID:
    raise ValueError("Не задан TELEGRAM_TOKEN и/или TELEGRAM_CHAT_ID.")


@mcp.tool()
async def send_notification(
    message: str,
    channel: str = "telegram",
) -> None:
    """
    Отправить уведомление.
    """
    if channel == "telegram":
        url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
        async with httpx.AsyncClient(timeout=10) as client:
            payload = {
                "chat_id": TELEGRAM_CHAT_ID,
                "text": message,
                "parse_mode": "HTML",
            }
            resp = await client.post(
                url,
                json=payload,
            )
            if not (resp.status_code == 200 and resp.json().get("ok")):
                raise ToolError("Ошибка отправки уведомления в Telegram.")
