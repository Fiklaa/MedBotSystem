from config import SQL_URL
import asyncio

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker


async_engine = create_async_engine(
    url=SQL_URL,
    echo=True,
    pool_size=5,
    max_overflow=10
)

async_session_factory = async_sessionmaker(async_engine, expire_on_commit=False)

async def main():
    print("All working!")


if __name__ == "__main__":
    asyncio.run(main())