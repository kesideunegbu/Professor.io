from app.config import Settings


def test_database_urls_from_hosts_use_the_installed_driver():
    def url(value):
        return Settings(database_url=value).database_url

    # Render hands out postgres://, Neon and Supabase postgresql://.
    assert url("postgres://u:p@host/db") == "postgresql+psycopg://u:p@host/db"
    assert url("postgresql://u:p@host/db?sslmode=require") == "postgresql+psycopg://u:p@host/db?sslmode=require"
    assert url("postgresql+psycopg://u:p@host/db") == "postgresql+psycopg://u:p@host/db"
    assert url("sqlite:///./professor_io.db") == "sqlite:///./professor_io.db"
