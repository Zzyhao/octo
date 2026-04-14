import argparse
import asyncio
from pathlib import Path

from opentele.api import UseCurrentSession
from opentele.td import TDesktop


async def run(tdata_dir: str, session_file: str) -> None:
    tdesk = TDesktop(tdata_dir)
    if not tdesk.isLoaded():
        raise RuntimeError(
            f"无法从 tdata 读取账号: {tdata_dir}. 请确认目录有效且已登录。"
        )

    client = await tdesk.ToTelethon(session=session_file, flag=UseCurrentSession)
    await client.connect()
    try:
        me = await client.get_me()
        print(me)
    finally:
        await client.disconnect()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="将 Telegram Desktop tdata 转为 Telethon session 并输出 get_me()."
    )
    parser.add_argument("--tdata", required=True, help="tdata 目录路径")
    parser.add_argument(
        "--session",
        default="telethon.session",
        help="输出的 session 文件路径，默认: telethon.session",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    tdata_path = Path(args.tdata).expanduser().resolve()
    session_path = Path(args.session).expanduser().resolve()

    asyncio.run(run(str(tdata_path), str(session_path)))


if __name__ == "__main__":
    main()
