variable "name" { type = string }
variable "location" { type = string }
variable "resource_group" { type = string }
variable "retention_days" { type = number }
variable "tags" { type = map(string) }
resource "azurerm_storage_account" "environment" {
  name                            = var.name
  location                        = var.location
  resource_group_name             = var.resource_group
  account_tier                    = "Standard"
  account_replication_type        = "LRS"
  min_tls_version                 = "TLS1_2"
  https_traffic_only_enabled      = true
  public_network_access_enabled   = false
  shared_access_key_enabled       = false
  allow_nested_items_to_be_public = false
  tags                            = var.tags
  blob_properties {
    versioning_enabled = true
    delete_retention_policy {
      days = var.retention_days
    }
  }
}
output "id" { value = azurerm_storage_account.environment.id }
