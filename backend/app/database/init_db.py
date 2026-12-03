from app.database.connection import Base, engine
from app.database.financial_model import FinancialMetric


def initialize_database():

    Base.metadata.create_all(bind=engine)

    print("FINRAG DATABASE INITIALIZED")


if __name__ == "__main__":
    initialize_database()
