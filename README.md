# Azure Enterprise MLOps Landing Zone

![Terraform](https://img.shields.io/badge/Terraform-%3E%3D1.9.0-623CE4?logo=terraform)
![Azure](https://img.shields.io/badge/Cloud-Microsoft%20Azure-0078D4?logo=microsoftazure)
![Security](https://img.shields.io/badge/Security-SAST%20%7C%20SCA%20%7C%20DAST-success)

Enterprise Azure Machine Learning platform with ADLS Gen2 (`is_hns_enabled = true`), Key Vault, Application Insights, System-Assigned Managed Identity, and an Inference API.

## Architecture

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

## Zero-Trust & Compliance Baseline

| Control | Standard | Implementation |
|---|---|---|
| Data Lake TLS | CIS Azure 3.1 | `min_tls_version = "TLS1_2"`, `is_hns_enabled = true` |
| Key Vault Protection | CIS Azure 8.4 | `purge_protection_enabled = true` |
| Identity | NIST SP 800-53 IA-2 | System-Assigned Managed Identity |

## Repository Structure

```text
├── .github/workflows/
│   ├── infra-cicd.yml          # Terraform fmt/validate, tfsec, checkov, OIDC plan/apply
│   └── app-cicd.yml            # pytest, bandit, semgrep, pip-audit, trivy, deploy, OWASP ZAP
├── pipelines/
│   ├── azure-pipelines-infra.yml
│   └── azure-pipelines-app.yml
├── infra/
│   ├── environments/
│   │   ├── dev/
│   │   └── prod/
│   └── modules/
└── app/                        # Hardened non-root FastAPI microservice + Dockerfile + tests
```
