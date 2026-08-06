import asyncio
from sqlalchemy.future import select
from app.db.session import engine, AsyncSessionLocal
from app.db.base import Base
from app.models import User, UserRole
from app.core.security import get_password_hash
from app.utils.logger import logger


async def init_db():
    logger.info("Initializing database tables...")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with AsyncSessionLocal() as session:
        result = await session.execute(
            select(User).where(User.email == "admin@visionattend.ai")
        )
        admin_user = result.scalars().first()
        if not admin_user:
            logger.info("Creating default Super Admin user...")
            admin_user = User(
                email="admin@visionattend.ai",
                hashed_password=get_password_hash("Admin@123456"),
                full_name="System Administrator",
                role=UserRole.ADMIN,
                is_active=True,
            )
            session.add(admin_user)
            await session.commit()
            logger.info("Default Admin user created successfully: admin@visionattend.ai / Admin@123456")
        else:
            logger.info("Super Admin user already exists.")


if __name__ == "__main__":
    asyncio.run(init_db())
