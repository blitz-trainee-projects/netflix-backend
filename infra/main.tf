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
