# Het container-image van de backend. Standaard een openbaar voorbeeld-image van Microsoft,
# totdat je eigen image in de registry staat. Later geef je de tag van je eigen image mee.
variable "backend_image" {
  description = "Volledige image-naam van de backend, inclusief tag."
  type        = string
  default     = "mcr.microsoft.com/azuredocs/containerapps-helloworld:latest"
}

# Geheimen: geef ze mee met een environment variable (TF_VAR_db_password, TF_VAR_api_key).
# Zet ze nooit in een bestand dat in git komt.
variable "db_password" {
  description = "Wachtwoord van de PostgreSQL-database."
  type        = string
  sensitive   = true
}

variable "api_key" {
  description = "Sleutel voor PUT en DELETE op films (header X-API-Key)."
  type        = string
  sensitive   = true
}

# Geen geheimen, maar ook niet in git: geef ze mee met TF_VAR_db_host en de andere TF_VAR_-variabelen.
variable "db_host" {
  description = "Hostnaam van de PostgreSQL-server."
  type        = string
}

variable "db_name" {
  description = "Naam van de database."
  type        = string
  default     = "netflix"
}

variable "db_user" {
  description = "Gebruikersnaam voor de database."
  type        = string
  default     = "netflixadmin"
}
