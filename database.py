from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
from config import settings
from typing import AsyncGenerator

# Создаем асинхронный движок с дополнительными параметрами
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=True,  # логировать SQL запросы (полезно для разработки)
    pool_size=5,  # размер пула соединений
    max_overflow=10,  # максимум дополнительных соединений
)

# Создаем фабрику сессий
async_session_maker = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False,
)

# Базовый класс для моделей
class Base(DeclarativeBase):
    """Базовый класс для всех моделей БД"""
    
    # Можно добавить общие для всех моделей методы
    def __repr__(self):
        """Человекочитаемое представление модели"""
        columns = []
        for col in self.__table__.columns.keys():
            value = getattr(self, col)
            columns.append(f"{col}={value!r}")
        return f"{self.__class__.__name__}({', '.join(columns)})"
    
    
async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Dependency для получения сессии БД в эндпоинтах.
    Использование: session: AsyncSession = Depends(get_session)
    """
    async with async_session_maker() as session:
        try:
            yield session
        finally:
            await session.close()