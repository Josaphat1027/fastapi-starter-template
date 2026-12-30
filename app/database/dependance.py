from collections.abc import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.config import AsyncSessionLocal
async def get_db() -> AsyncGenerator[AsyncSession, None]:
     async with AsyncSessionLocal() as db:
        try:
         yield db
        except:
          await db.rollback()
          raise 

