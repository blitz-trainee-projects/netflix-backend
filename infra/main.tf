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
}
