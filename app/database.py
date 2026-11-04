from peewee import PostgresqlDatabase

from app.config import settings

# Dit opent nog geen verbinding. Dat gebeurt pas bij `with db:` in de service.
db = PostgresqlDatabase(
    settings.db_name,
    host=settings.db_host,
    port=settings.db_port,
    user=settings.db_user,
    password=settings.db_password,
    sslmode="require",  # Azure accepteert alleen versleutelde verbindingen.
    connect_timeout=10,  # Geef na 10 seconden op, bijvoorbeeld als de firewall je blokkeert.
)
