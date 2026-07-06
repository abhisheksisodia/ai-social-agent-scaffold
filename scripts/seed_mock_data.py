"""
Seed the local database with fixture data for development.
Run: python scripts/seed_mock_data.py
"""
from src.social_agent.db.session import engine
from src.social_agent.db.models import Base, AgentRun


def seed():
    Base.metadata.create_all(bind=engine)
    print("Tables created.")


if __name__ == "__main__":
    seed()
