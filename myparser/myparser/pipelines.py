from venv import logger

from itemadapter import ItemAdapter
from sqlalchemy import create_engine, insert
from contextlib import contextmanager
from sqlalchemy.orm import scoped_session, sessionmaker
from myparser.models import Base

from .db import get_connection_string
from .models import VacanciesTable, Base

class DatabasePipeline:
    def __init__(self):
        self.engine = create_engine(
            get_connection_string(),
            pool_size=10,
            max_overflow=20,
            pool_pre_ping=True,
            pool_recycle=3600
        )
        Base.metadata.create_all(self.engine)
        self.session_factory = scoped_session(
            sessionmaker(
                bind=self.engine,
                autocommit=False,
                autoflush=False
            )
        )

    @contextmanager
    def session_scope(self):
        session = self.session_factory()
        try:
            yield session
            session.commit()
        except Exception as e:
            session.rollback()
            logger.error(f"Database operation failed: {e}")
            raise
        finally:
            session.close()

    def process_item(self, item, spider):
        adapter = ItemAdapter(item)
        vacancy_data = {
            "title": adapter.get("title"),
            "salary": adapter.get("salary", "Не указано"),
            "company": adapter.get("company"),
            "rating": adapter.get("rating", None),
            "city": adapter.get("city", None),
            "remote": adapter.get("remote", None),
            "experience": adapter.get("experience", None),
            "link": adapter.get("link", None)
        }

        try:
            with self.session_scope() as session:
                stmt = insert(VacanciesTable).values(**vacancy_data)
                session.execute(stmt)
                logger.debug(f"Processed vacancy: {vacancy_data['title']}")
        except Exception as e:
            logger.error(f"Error saving vacancy {vacancy_data.get('title')}: {e}")
            raise

        return item

    def close_spider(self, spider):
        self.session_factory.remove()
        self.engine.dispose()
        logger.info("Database connection closed")