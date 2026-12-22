variable "prefix" { type = string }
variable "location" { type = string }
variable "resource_group" { type = string }
variable "network" { type = string }
variable "subnet" { type = string }
variable "tags" { type = map(string) }
resource "azurerm_virtual_network" "environment" {
  name                = "vnet-${var.prefix}"
  location            = var.location
  resource_group_name = var.resource_group
  address_space       = [var.network]
  tags                = var.tags
}
resource "azurerm_subnet" "workload" {
  name                            = "workload"
  resource_group_name             = var.resource_group
  virtual_network_name            = azurerm_virtual_network.environment.name
  address_prefixes                = [var.subnet]
  default_outbound_access_enabled = false
}
resource "azurerm_network_security_group" "workload" {
  name                = "nsg-${var.prefix}"
  location            = var.location
  resource_group_name = var.resource_group
  tags                = var.tags
  security_rule {
    name                       = "DenyInbound"
    priority                   = 100
    direction                  = "Inbound"
    access                     = "Deny"
    protocol                   = "*"
    source_port_range          = "*"
    destination_port_range     = "*"
    source_address_prefix      = "*"
    destination_address_prefix = "*"
  }
}
resource "azurerm_subnet_network_security_group_association" "workload" {
  subnet_id                 = azurerm_subnet.workload.id
  network_security_group_id = azurerm_network_security_group.workload.id
}
output "subnet_id" { value = azurerm_subnet.workload.id }
