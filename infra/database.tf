# De PostgreSQL-server is met de hand gemaakt, in rg-netflix. Dit blok laat Terraform hem overnemen.
import {
  to = azurerm_postgresql_flexible_server.db
  id = "${data.azurerm_subscription.current.id}/resourceGroups/rg-netflix/providers/Microsoft.DBforPostgreSQL/flexibleServers/netflix-db-jeipe"
}

# De database. Het wachtwoord staat niet in de code: die is met de hand ingesteld in Azure,
# en Terraform kan het niet uitlezen. Daarom negeren we het wachtwoord bij het plannen.
resource "azurerm_postgresql_flexible_server" "db" {
  name                          = "netflix-db-jeipe"
  resource_group_name           = "rg-netflix"
  location                      = "northeurope"
  version                       = "18"
  sku_name                      = "B_Standard_B1ms"
  zone                          = "2"
  administrator_login           = "netflixadmin_jeipe"
  storage_mb                    = 32768
  storage_tier                  = "P4"
  storage_type                  = "Premium_LRS"
  auto_grow_enabled             = false
  backup_retention_days         = 7
  geo_redundant_backup_enabled  = false
  public_network_access_enabled = true

  # Het resource-blok wordt door Terraform gegenereerd. De regels hieronder zijn bewust aangepast:
  # storage_iops laten we weg, want de provider wijst de waarde van Azure (120) af.

  lifecycle {
    # Een per ongeluk verwijderde database is niet terug te halen. Terraform weigert dat dan.
    prevent_destroy = true

    # Wachtwoord en IOPS beheert Azure of jij met de hand. Terraform mag ze niet overschrijven.
    ignore_changes = [administrator_password]
  }
}

# 0.0.0.0 t/m 0.0.0.0 is de afspraak van Azure voor "alle diensten binnen Azure",
# dus niet "het hele internet". Ook diensten van andere Azure-klanten vallen hieronder:
# wachtwoord en TLS beschermen de database dan nog.
resource "azurerm_postgresql_flexible_server_firewall_rule" "azure_services" {
  name             = "allow-azure-services"
  server_id        = azurerm_postgresql_flexible_server.db.id
  start_ip_address = "0.0.0.0"
  end_ip_address   = "0.0.0.0"
}
