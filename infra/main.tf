# Terraform zelf en de providers die het project gebruikt.
terraform {
  # Minimale Terraform-versie. Dit voorkomt dat een oudere versie je code verkeerd leest.
  required_version = ">= 1.5.0"

  required_providers {
    azurerm = {
      # Vandaan haalt Terraform de provider. Voor Azure is dat altijd hashicorp/azurerm.
      source = "hashicorp/azurerm"
      # "~> 5.0" accepteert 5.x, maar nooit 6.0. Zo blijven breaking changes buiten beeld.
      version = "~> 5.0"
    }
  }

  # Remote state: de state staat in de container tfstate, niet op je laptop of in git.
  backend "azurerm" {
    resource_group_name  = "rg-netflix-tfstate"
    storage_account_name = "tfstatejeipe"
    container_name       = "tfstate"
    # Naam van het state-bestand in de container. Dit is geen access key.
    key = "netflix.terraform.tfstate"
    # Inloggen met je Azure-account (Entra ID) in plaats van een access key.
    use_azuread_auth = true
  }
}

# Het subscription-ID van de login, zodat we het niet in de code hoeven te zetten.
data "azurerm_subscription" "current" {}

# rg-netflix-app bestond al, handmatig gemaakt. Dit blok laat Terraform hem overnemen
# in plaats van hem opnieuw aan te maken.
import {
  to = azurerm_resource_group.app
  id = "${data.azurerm_subscription.current.id}/resourceGroups/rg-netflix-app"
}

# De resource group van deze laag: alles van de app staat hierin.
resource "azurerm_resource_group" "app" {
  name     = "rg-netflix-app"
  location = "westeurope"
}

# Hier komen de logs van de app terecht.
resource "azurerm_log_analytics_workspace" "logs" {
  name = "log-netflix-app"
  # Bewust in northeurope, niet in de regio van de resource group.
  location                     = "northeurope"
  resource_group_name          = azurerm_resource_group.app.name
  sku                          = "PerGB2018"
  retention_in_days            = 30
  local_authentication_enabled = false
}

# Hier staat de image van de backend. De naam moet wereldwijd uniek zijn en mag alleen kleine letters en cijfers bevatten.
resource "azurerm_container_registry" "registry" {
  name                = "acrnetflixapp"
  resource_group_name = azurerm_resource_group.app.name
  # Bewust in northeurope, omdat westeurope vol zit.
  location = "northeurope"
  sku      = "Basic"
  # Het admin-account uit: pulls gaan later met een managed identity, niet met een wachtwoord.
  admin_enabled = false
}
