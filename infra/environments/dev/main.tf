module "mlops" {
  source      = "../../modules/mlops_core"
  environment = "dev"
  location    = var.location
  tags        = var.tags
}
