import os
from datetime import datetime
from typing import Optional

from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker


DB_URL = os.getenv("ANALYZER_DB_URL", "sqlite:///./analyzer.db")

engine = create_engine(DB_URL, connect_args={"check_same_thread": False} if DB_URL.startswith("sqlite") else {})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class Analysis(Base):
    __tablename__ = "analyses"

    id = Column(Integer, primary_key=True, index=True)
    file_name = Column(String(512), nullable=False)
    file_path = Column(String(1024), nullable=False)
    query = Column(Text, nullable=False)
    status = Column(String(32), nullable=False, default="pending")
    result = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, nullable=False)


def init_db() -> None:
    Base.metadata.create_all(bind=engine)


def create_analysis(file_name: str, file_path: str, query: str, status: str = "pending") -> int:
    session = SessionLocal()
    try:
        analysis = Analysis(
            file_name=file_name,
            file_path=file_path,
            query=query,
            status=status,
        )
        session.add(analysis)
        session.commit()
        session.refresh(analysis)
        return analysis.id
    finally:
        session.close()


def get_analysis(analysis_id: int) -> Optional[Analysis]:
    session = SessionLocal()
    try:
        return session.query(Analysis).filter(Analysis.id == analysis_id).first()
    finally:
        session.close()


def update_analysis(analysis_id: int, *, status: Optional[str] = None, result: Optional[str] = None) -> None:
    session = SessionLocal()
    try:
        analysis = session.query(Analysis).filter(Analysis.id == analysis_id).first()
        if analysis is None:
            return
        if status is not None:
            analysis.status = status
        if result is not None:
            analysis.result = result
        analysis.updated_at = datetime.utcnow()
        session.add(analysis)
        session.commit()
    finally:
        session.close()



