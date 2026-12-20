# Azure Terraform MLOps Platform

Production-grade Azure MLOps platform with Azure Machine Learning Workspace, ADLS Gen2, Key Vault, Application Insights, and an Inference API.

## Architecture & Industry Optimizations
- **Terraform (`infra/`)**: Modular Azure IaC with OIDC remote state, strict provider pinning (`azurerm ~> 4.0`), mandatory FinOps/Governance tagging, TLS 1.2+ enforcement, and Private Endpoint readiness.
- **GitHub Actions (`.github/workflows/`)**:
  - `infra-cicd.yml`: `terraform fmt/validate`, `tfsec` & `checkov` (IaC SAST), OIDC Plan & Apply.
  - `app-cicd.yml`: `pytest`, `bandit` & `semgrep` (SAST), `pip-audit` & `trivy` (SCA/Container), Azure Deploy, `OWASP ZAP` (DAST).
- **Azure DevOps (`pipelines/`)**: Multi-stage `azure-pipelines-infra.yml` & `azure-pipelines-app.yml` with approval gates.
- **Application (`app/`)**: Non-root hardened FastAPI microservice with unit tests.
