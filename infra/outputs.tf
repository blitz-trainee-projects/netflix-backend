# De adressen van de backend en de frontend. Na apply zie je ze met `terraform output`.

# De backend: het adres van de container app, via https.
output "backend_url" {
  description = "URL van de backend (container app)."
  value       = "https://${azurerm_container_app.backend.ingress[0].fqdn}"
}

# De frontend: het adres van de static web app, via https.
output "frontend_url" {
  description = "URL van de frontend (static web app)."
  value       = "https://${azurerm_static_web_app.frontend.default_host_name}"
}
