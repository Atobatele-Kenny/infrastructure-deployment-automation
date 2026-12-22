terraform {
  required_version = ">= 1.6"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 4.0"
    }
  }
}
provider "azurerm" {
  features {}
  subscription_id = var.subscription_id
}
resource "azurerm_resource_group" "environment" {
  name     = "rg-${var.prefix}"
  location = var.location
  tags     = local.tags
}
locals {
  tags = { environment = var.environment, owner = var.owner, managed_by = "terraform" }
}
module "network" {
  source         = "./modules/network"
  prefix         = var.prefix
  location       = var.location
  resource_group = azurerm_resource_group.environment.name
  network        = var.network
  subnet         = var.subnet
  tags           = local.tags
}
module "storage" {
  source         = "./modules/storage"
  name           = var.storage_name
  location       = var.location
  resource_group = azurerm_resource_group.environment.name
  retention_days = var.retention_days
  tags           = local.tags
}
output "subnet_id" { value = module.network.subnet_id }
output "storage_id" { value = module.storage.id }
