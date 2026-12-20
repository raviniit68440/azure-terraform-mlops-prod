# Azure Enterprise MLOps Landing Zone

![Terraform](https://img.shields.io/badge/Terraform-%3E%3D1.9.0-623CE4?logo=terraform)
![Azure](https://img.shields.io/badge/Cloud-Microsoft%20Azure-0078D4?logo=microsoftazure)
![Security](https://img.shields.io/badge/Security-SAST%20%7C%20SCA%20%7C%20DAST-success)
![CAF](https://img.shields.io/badge/Framework-Azure%20CAF-blue)

## Executive Summary

Enterprise Azure Machine Learning platform with ADLS Gen2 (`is_hns_enabled = true`), Key Vault, Application Insights, System-Assigned Managed Identity, and an Inference API.

## Architecture Diagram

```mermaid
flowchart LR
    GHA[GitHub Actions / ADO] -->|OIDC| TF[Terraform]
    TF --> RG[rg-mlops-prod-eus2-001]
    RG --> MLW[mlw-mlops-prod-eus2-001]
    MLW --> ADLS[stmlopsprod001<br/>ADLS Gen2]
    MLW --> KV[kv-mlops-prod-eus2-001]
    MLW --> APPI[appi-mlops-prod-eus2-001]
    GHA -->|SAST/SCA/DAST| APP[MLOps Inference API]
```

## Zero-Trust, Compliance & Governance Matrix

| Control | Standard | Implementation |
|---|---|---|
| Data Lake TLS | CIS Azure 3.1 | `min_tls_version = "TLS1_2"`, `is_hns_enabled = true` |
| Key Vault Protection | CIS Azure 8.4 | `purge_protection_enabled = true` |
| Identity | NIST SP 800-53 IA-2 | System-Assigned Managed Identity |

## CI/CD & DevSecOps Pipeline Architecture

### 1. GitHub Actions (`.github/workflows/`)
- **`infra-cicd.yml`**:
  - `terraform fmt -check` & `terraform validate`
  - **IaC SAST**: `tfsec` (hard-fail on high/critical) & `checkov` (SARIF uploaded to GitHub Security tab)
  - **OIDC Authentication**: Passwordless `azure/login@v2` using federated credentials
  - **Plan & Apply**: Automated `terraform plan` on PRs; gated `terraform apply` on `main`
- **`app-cicd.yml`** *(where applicable)*:
  - **Unit Tests**: `pytest`
  - **SAST**: `bandit` & `semgrep` (`p/python`, `p/owasp-top-ten`)
  - **SCA**: `pip-audit` for Python dependencies & `trivy` for container image vulnerabilities
  - **DAST**: `OWASP ZAP` baseline scan post-deployment

### 2. Azure DevOps (`pipelines/`)
- **`azure-pipelines-infra.yml`**: Multi-stage pipeline (`Validate_And_SAST` → `Plan` → `Apply` with `production` environment approval gate).
- **`azure-pipelines-app.yml`** *(where applicable)*: Multi-stage pipeline (`SAST_And_SCA` → `Build_And_Trivy` → `Deploy_And_DAST`).

---

## Prerequisites & OIDC Setup

1. **Azure CLI** (`>= 2.60`) & **Terraform** (`>= 1.9.0`)
2. **Remote State Backend**:
   ```bash
   az group create -n rg-tfstate-prod -l eastus2
   az storage account create -n sttfstateprod001 -g rg-tfstate-prod --sku Standard_LRS --min-tls-version TLS1_2
   az storage container create -n tfstate --account-name sttfstateprod001
   ```
3. **GitHub Secrets**: Configure `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, and `AZURE_SUBSCRIPTION_ID` for OIDC.

## Quick Start

```bash
cd infra/environments/prod || cd infra
terraform init
terraform plan -out=tfplan
terraform apply tfplan
```
