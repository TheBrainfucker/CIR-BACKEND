from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context
import os
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app.models import Base
from dotenv import load_dotenv


load_dotenv()
config = context.config
fileConfig(config.config_file_name)

# Environment detection - same logic as database.py
env = os.getenv("ENVIRONMENT", "local").lower()
if env == "docker":
    DATABASE_URL = os.getenv("DATABASE_URL_DOCKER")
elif env == "azure":
    DATABASE_URL = os.getenv("DATABASE_URL_AZURE")
else:
    DATABASE_URL = os.getenv("DATABASE_URL_LOCAL")

# Convert async URL to sync URL for Alembic
DATABASE_URL = DATABASE_URL.replace("postgresql+asyncpg://", "postgresql://")

# Set the URL in config
if DATABASE_URL:
    config.set_main_option("sqlalchemy.url", DATABASE_URL)

target_metadata = Base.metadata

def run_migrations_offline():
    context.configure(
        url=DATABASE_URL, target_metadata=target_metadata, literal_binds=True, compare_type=True
    )
    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata, compare_type=True
        )
        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
