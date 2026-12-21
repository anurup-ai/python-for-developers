import fastapi
import pydantic
import sqlalchemy
import sys
import platform


def main():
    print("=" * 45)
    print("PYTHON ENVIRONMENT COMPARISON")
    print("=" * 45)

    print(f"Python Version : {sys.version.split()[0]}")
    print(f"Platform       : {platform.platform()}")

    print("-" * 45)
    print(f"FastAPI        : {fastapi.__version__}")
    print(f"Pydantic       : {pydantic.__version__}")
    print(f"SQLAlchemy     : {sqlalchemy.__version__}")
    print("-" * 45)

    print("Application executed successfully!")


if __name__ == "__main__":
    main()
