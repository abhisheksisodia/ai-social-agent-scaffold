from sqlalchemy import Column, String, DateTime, JSON, func
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


class AgentRun(Base):
    __tablename__ = "agent_runs"

    thread_id = Column(String, primary_key=True)
    market = Column(String, nullable=False)
    status = Column(String, default="running")
    approvals = Column(JSON, default=dict)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
