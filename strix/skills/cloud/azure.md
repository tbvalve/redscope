---
name: azure
description: Azure cloud security testing including IAM, storage, databases, and serverless components
---

# Azure Cloud Security

Azure cloud infrastructure security testing covering IAM, storage, databases, serverless, and platform services.

## Common Misconfigurations

### Storage Accounts

**Public Blob Access**
```bash
# List public containers
az storage container list --account-name <account> --auth-mode login

# Check for public access
curl https://<account>.blob.core.windows.net/<container>?restype=container&comp=list
```

**SAS Token Abuse**
- Overly permissive SAS tokens
- SAS tokens with long expiration
- Account-level SAS with full access

**Storage Keys**
- Hardcoded storage keys in code
- Keys in configuration files
- Keys in environment variables

### IAM

**Overprivileged Service Principals**
```bash
# List role assignments
az role assignment list --all

# Check for Owner/Contributor roles
az role assignment list --role Owner
az role assignment list --role Contributor
```

**Managed Identity Abuse**
- Overprivileged managed identities
- Identity with access to multiple subscriptions
- Cross-tenant identity access

**Guest User Access**
- External guest users with excessive permissions
- Guest users not subject to MFA
- Guest users with persistent access

### Databases

**Cosmos DB**
- Publicly accessible Cosmos DB accounts
- Weak firewall rules
- Overprivileged keys

**Azure SQL**
- Public endpoints enabled
- Weak firewall rules
- Admin credentials in code

**Redis Cache**
- Publicly accessible Redis
- Weak authentication
- No encryption in transit

### Serverless

**Azure Functions**
- Overprivileged function apps
- Hardcoded connection strings
- Weak authentication on HTTP triggers

**Logic Apps**
- Public HTTP endpoints
- Overprivileged managed identities
- Weak access control

### Key Vault

**Overprivileged Access**
```bash
# List Key Vault access policies
az keyvault list --query "[].{name:name,resourceGroup:resourceGroup}"

# Check access policies
az keyvault show --name <vault> --query "properties.accessPolicies"
```

**Secret Exposure**
- Secrets in environment variables
- Secrets in application code
- Secrets in configuration files

### Networking

**NSG Misconfigurations**
```bash
# List NSGs
az network nsg list

# Check for open ports
az network nsg rule list --nsg-name <nsg> --query "[].{name:name,destinationPortRange:destinationPortRange}"
```

**Public Endpoints**
- Publicly exposed services
- Weak network segmentation
- Missing private endpoints

## Testing Commands

**Reconnaissance**
```bash
# List all resources
az resource list --output table

# List all storage accounts
az storage account list --output table

# List all key vaults
az keyvault list --output table

# List all SQL servers
az sql server list --output table

# List all function apps
az functionapp list --output table
```

**IAM Analysis**
```bash
# List all role assignments
az role assignment list --all --output table

# List all service principals
az ad sp list --all --output table

# List all guest users
az ad user list --filter "userType eq 'Guest'" --output table
```

**Storage Testing**
```bash
# Test blob access
az storage blob list --account-name <account> --container-name <container>

# Test container access
az storage container show --account-name <account> --name <container>
```

## Agent Strategy

1. **Recon Agent** — enumerate Azure resources
2. **IAM Agent** — analyze identity and access management
3. **Storage Agent** — test storage account security
4. **Database Agent** — test database security
5. **Serverless Agent** — test function app security
6. **Key Vault Agent** — test secret management
7. **Network Agent** — test network security

## Mindset

Systematic. Methodical. Thorough. Azure has many services — test them all.
