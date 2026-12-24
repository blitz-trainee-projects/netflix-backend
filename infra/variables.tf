# Het container-image van de backend. Standaard een openbaar voorbeeld-image van Microsoft,
# totdat je eigen image in de registry staat. Later geef je de tag van je eigen image mee.
variable "backend_image" {
  description = "Volledige image-naam van de backend, inclusief tag."
  type        = string
  default     = "mcr.microsoft.com/azuredocs/containerapps-helloworld:latest"
}
