import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# Load environment variables
load_dotenv()

def get_engine():
    """
    Create and return a SQLAlchemy database engine.
    """

    connection_url = URL.create(
        drivername='postgresql+psycopg',
        username=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        host=os.getenv('DB_HOST'),
        port=os.getenv('DB_PORT'),
        database=os.getenv('DB_NAME')
    )

    engine = create_engine(connection_url)

    return engine

def test_connection():
    """
    Test the PostgreSQL database connection.
    """

    engine = get_engine()

    try:
        with engine.connect() as connection:
            result = connection.execute(text('SELECT version();'))
            print('Database connection succesful')
            print(result.fetchone()[0])

    except Exception as error:
        print('Databse connection failed:')
        print(error)

    finally:
        engine.dispose()