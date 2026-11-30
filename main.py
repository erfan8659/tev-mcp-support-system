
import asyncio
import sys

from mcp import ClientSession
from mcp.client.stdio import stdio_client, StdioServerParameters

from tev import Manager


async def main():

    # دریافت تیکت از کاربر
    text = input("Enter your ticket: ")

    # تحلیل تیکت توسط TEV
    result = Manager(text).request()

    print("Department:", result["department"])
    print("Urgency:", result["urgency"])

    # تنظیمات اجرای MCP Server به روش STDIO
    server_params = StdioServerParameters(
        command=sys.executable,
        args=["server.py"],
        env=None
    )

    # اتصال محلی به MCP Server
    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            # راه‌اندازی ارتباط MCP
            await session.initialize()

            # اجرای ابزار MCP
            response = await session.call_tool(
                "create_ticket_report",
                arguments={
                    "department": result["department"],
                    "message": text,
                    "urgency": str(result["urgency"])
                }
            )

            print("\nMCP Result:")

            for item in response.content:
                if hasattr(item, "text"):
                    print(item.text)


if __name__ == "__main__":
    asyncio.run(main())
