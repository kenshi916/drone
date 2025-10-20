import asyncio
from .config import Config
from .mavsdk_bridge import mock_telemetry_loop
from .telemetry_client import send_telemetry_and_listen

async def main():
    cfg = Config()
    await send_telemetry_and_listen(cfg, mock_telemetry_loop(cfg))

if __name__ == "__main__":
    asyncio.run(main())
