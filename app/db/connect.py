from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "sqlite+aiosqlite:///././test.db"

engine = create_async_engine(DATABASE_URL, echo=False)


async_session = sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)
Base = declarative_base()

async def init_db():
    async with engine.begin() as conn:
        print('[CREATE TABLES]')
        await conn.run_sync(Base.metadata.create_all)