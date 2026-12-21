from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Leest de instellingen uit .env. Ontbreekt er iets, dan start de app niet."""

    # hide_input_in_errors zorgt dat je wachtwoord niet in een foutmelding terechtkomt.
    model_config = SettingsConfigDict(env_file=".env", extra="ignore", hide_input_in_errors=True)

    db_host: str
    db_port: int = 5432
    db_name: str
    db_user: str
    db_password: str

    fe_protocol: str
    fe_domain: str
    fe_port: int

    # Sleutel die PUT en DELETE op films vraagt (header X-API-Key). Nooit in code zetten.
    api_key: str

    @property
    def frontend_origin(self) -> str:
        """Het adres van de frontend, bijvoorbeeld http://localhost:1234. Dit is de enige origin die CORS toelaat."""
        return f"{self.fe_protocol}://{self.fe_domain}:{self.fe_port}"

settings = Settings()
