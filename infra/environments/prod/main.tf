module "mlops" {
  source      = "../../modules/mlops_core"
  environment = "prod"
  location    = var.location
  tags        = var.tags
}
