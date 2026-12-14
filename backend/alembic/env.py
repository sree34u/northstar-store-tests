
import os
import sys
from pathlib import Path

from alembic import context
from sqlalchemy import engine_from_config, pool
from dotenv import load_dotenv


# --------------------------------------------------
# Project configuration
# --------------------------------------------------

# Locate the Northstar repository root.
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Make the repository root importable.
sys.path.insert(0, str(PROJECT_ROOT))

# Load environment variables from root .env.
load_dotenv(PROJECT_ROOT / ".env")


# --------------------------------------------------
# SQLAlchemy models and metadata
# --------------------------------------------------

from backend.app.database import Base
from backend.app import models


# Importing models registers Product with Base.
target_metadata = Base.metadata


# --------------------------------------------------
# Alembic configuration
# --------------------------------------------------

config = context.config

database_url = os.getenv("DATABASE_URL")

if not database_url:
    raise ValueError(
        "DATABASE_URL is missing. "
        "Check the root .env file."
    )

# Escape percent signs for ConfigParser interpolation.
config.set_main_option(
    "sqlalchemy.url",
    database_url.replace("%", "%%"),
)


# --------------------------------------------------
# Offline migrations
# --------------------------------------------------

def run_migrations_offline():

    url = config.get_main_option("sqlalchemy.url")

    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


# --------------------------------------------------
# Online migrations
# --------------------------------------------------

def run_migrations_online():

    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:

        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
        )

        with context.begin_transaction():
            context.run_migrations()


# --------------------------------------------------
# Execute migrations
# --------------------------------------------------

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
