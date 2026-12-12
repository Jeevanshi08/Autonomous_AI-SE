import asyncio
 
from sqlalchemy import text
 
from app.db.session import engine
 
 
async def test_database_connection():
    async with engine.connect() as connection:
        result = await connection.execute(text("SELECT 1"))
        assert result.scalar_one() == 1
 
 
if __name__ == "__main__":
    asyncio.run(test_database_connection())
    print("PostgreSQL connection successful")
 