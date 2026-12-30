# Configuratie van de azurerm-provider: hiermee praat Terraform met Azure.
provider "azurerm" {
  # Verplicht blok, ook al is het leeg. Hier zet je later extra instellingen voor de provider.
  features {}

  # Geen subscription-id of wachtwoord in deze code. Terraform gebruikt je login
  # van `az login` (of Cloud Shell), dus er staat niets geheims in git.
}
