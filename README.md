
# NWind End-to-End Data Engineering & CI/CD Pipeline

An end-to-end Azure Data Engineering project using SQL Server, Azure Data Factory (ADF), Azure Data Lake Storage Gen2 (ADLS), Azure Databricks, and Delta Live Tables (DLT).

This project demonstrates the complete data engineering lifecycle, from extracting data from an on-premises SQL Server database to ingesting, transforming, and organizing data using the Medallion Architecture.

It also demonstrates CI/CD implementation for Azure Data Factory using Azure DevOps and manual multi-environment deployment of Azure Databricks resources using Databricks Asset Bundles (DAB).

---

## 1. Project Architecture

```mermaid
flowchart TD
    A["SQL Server<br/>Northwind Database"]
    B["Self-Hosted Integration Runtime"]
    C["Azure Data Factory"]
    D["Azure Data Lake Storage Gen2<br/>Raw Data"]
    E["Azure Databricks<br/>Delta Live Tables"]

    F["Bronze Layer<br/>Raw Data"]
    G["Silver Layer<br/>Cleansed Data"]
    H["Gold Layer<br/>Business-Ready Data"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
```

## 2. Project Overview

The project consists of two major workflows.

### Data Engineering Workflow

SQL Server → Azure Data Factory → ADLS Gen2 → Azure Databricks DLT → Bronze → Silver → Gold.

### CI/CD Workflow

- Azure Data Factory CI/CD using Azure DevOps YAML pipelines.
- Azure Databricks deployment using Databricks Asset Bundles and Databricks CLI.
- Separate deployment configurations for Development, QA, and Production environments.

---

## 3. Data Engineering Workflow

### Step 1: Source Database - SQL Server

- Northwind relational database is used as the source system.
- Contains business entities such as Customers, Orders, Products, Employees, and Suppliers.
- SQL Server hosts the source tables.

### Step 2: Data Ingestion - Azure Data Factory

- Azure Data Factory connects to the on-premises SQL Server.
- Self-Hosted Integration Runtime enables connectivity between the on-premises database and Azure.
- ADF pipelines extract data from SQL Server.
- Extracted data is transferred to Azure Data Lake Storage Gen2.

### Step 3: Data Storage - Azure Data Lake Storage Gen2

- Stores the extracted source data.
- Acts as the landing zone for Databricks processing.
- Provides scalable cloud storage for downstream transformations.

### Step 4: Data Transformation - Azure Databricks DLT

Azure Databricks Delta Live Tables (DLT) is used to develop declarative data pipelines.

The Medallion Architecture organizes data into three layers.

| Layer | Description |
|---|---|
| Bronze | Raw ingestion of source data |
| Silver | Data cleansing, validation, and transformation |
| Gold | Business-ready analytical datasets |

DLT provides a structured approach to managing data transformations and pipeline execution.

---

## 4. Azure Data Factory CI/CD - Azure DevOps

Azure Data Factory CI/CD is implemented using Azure DevOps YAML pipelines.

### Continuous Integration (CI)

- Integrates Azure Data Factory with Git.
- Maintains development changes in the development branch.
- Validates ADF resources.
- Generates ARM templates for deployment.
- Publishes deployment artifacts.

### Continuous Deployment (CD)

- Deploys ADF resources using ARM templates.
- Uses Azure service connections for authentication.
- Supports environment-specific configurations.
- Deploys resources to QA and Production environments.

### ADF CI/CD Architecture

```mermaid
flowchart TD
    A["ADF Development"]
    B["Git Integration"]
    C["Azure DevOps CI Pipeline"]
    D["ARM Template Generation"]
    E["Deployment Artifact"]
    F["Azure DevOps CD Pipeline"]
    G["QA Environment"]
    H["Production Environment"]

    A --> B --> C --> D --> E --> F
    F --> G
    F --> H
```

### ADF Pipeline Files

| File | Description |
|---|---|
| ci_build.yaml | Builds and exports ADF ARM templates |
| cd_deploy.yaml | Handles deployment of ADF resources |
| cicdpipeline.yaml | Defines CI/CD pipeline orchestration |

---

## 5. Azure Databricks Deployment - Databricks Asset Bundles

Azure Databricks resources are managed and deployed using Databricks Asset Bundles (DAB).

Deployment is manually initiated from the local development environment using Databricks CLI.

### Implementation

- Defines Databricks resources using YAML.
- Maintains deployment configuration in `databricks.yml`.
- Organizes DLT pipeline definitions and Python source code.
- Configures separate deployment targets for Dev, QA, and Production.
- Maintains source code using Git and GitHub.
- Deploys Databricks resources using Databricks CLI.

### Databricks Deployment Architecture

```mermaid
flowchart TD
    A["Local Development - VS Code"]
    B["Git / GitHub Repository"]
    C["Databricks Asset Bundle"]
    D["Databricks CLI"]
    E["Bundle Validation"]
    F["Manual Deployment"]

    G["Development Workspace"]
    H["QA Workspace"]
    I["Production Workspace"]

    A --> B
    A --> C
    C --> D
    D --> E
    E --> F
    F --> G
    F --> H
    F --> I
```

### Deployment Commands

Validate the Development bundle:

```bash
databricks bundle validate -t dev
```

Deploy to Development:

```bash
databricks bundle deploy -t dev
```

Deploy to QA:

```bash
databricks bundle validate -t qa
databricks bundle deploy -t qa
```

Deploy to Production:

```bash
databricks bundle validate -t prod
databricks bundle deploy -t prod
```

Each deployment is manually triggered by executing the corresponding Databricks CLI command.

---

## 6. Environment Strategy

The project supports separate configurations for multiple environments.

| Environment | Purpose |
|---|---|
| Development | Development and initial testing |
| QA | Quality assurance and validation |
| Production | Production deployment |

Environment-specific configurations help maintain consistency and separation between deployments.

---

## 7. Technology Stack

| Category | Technologies |
|---|---|
| Source Database | SQL Server |
| Connectivity | Self-Hosted Integration Runtime |
| Data Ingestion | Azure Data Factory |
| Cloud Storage | Azure Data Lake Storage Gen2 |
| Data Processing | Azure Databricks, PySpark |
| Data Transformation | Delta Live Tables (DLT) |
| Data Architecture | Medallion Architecture |
| ADF CI/CD | Azure DevOps, YAML Pipelines |
| Databricks Deployment | Databricks Asset Bundles |
| Deployment Tool | Databricks CLI |
| Infrastructure Deployment | ARM Templates |
| Version Control | Git, GitHub |

---

## 8. Repository Structure

```text
NWind-end-to-end-CICD-pipeline/
│
├── ADF/
│   ├── factory/
│   ├── pipeline/
│   ├── linkedService/
│   ├── trigger/
│   └── cicd/
│       ├── ci_build.yaml
│       ├── cd_deploy.yaml
│       └── cicdpipeline.yaml
│
├── Databricks/
│   ├── databricks.yml
│   ├── resources/
│   │   └── pipeline/
│   │       └── nwind_dlt_pipeline.yml
│   └── src/
│       └── dlt/
│           └── bronze.py
│
├── dataset/
│
└── README.md
```

---

## 9. Prerequisites

- Microsoft Azure subscription.
- SQL Server with Northwind database.
- Azure Data Factory.
- Self-Hosted Integration Runtime.
- Azure Data Lake Storage Gen2.
- Azure Databricks workspace.
- Databricks CLI.
- Azure DevOps account.
- Git and GitHub.

---

## 10. Getting Started

### Clone the Repository

```bash
git clone https://github.com/manthanbari98/NWind-end-to-end-CICD-pipeline.git
```

Navigate to the project directory:

```bash
cd NWind-end-to-end-CICD-pipeline
```

Navigate to the Databricks bundle directory:

```bash
cd Databricks
```

Validate the Databricks bundle:

```bash
databricks bundle validate -t dev
```

Deploy the Databricks resources:

```bash
databricks bundle deploy -t dev
```

Azure Data Factory resources can be managed and deployed using the configured Azure DevOps pipelines.

---

## 11. Key Learning Outcomes

- Building end-to-end data ingestion pipelines.
- Connecting on-premises SQL Server with Azure Data Factory.
- Configuring Self-Hosted Integration Runtime.
- Implementing cloud data storage using ADLS Gen2.
- Developing declarative data pipelines using Databricks DLT.
- Implementing Medallion Architecture.
- Developing data transformations using PySpark.
- Implementing ADF CI/CD using Azure DevOps.
- Deploying Databricks resources using Asset Bundles.
- Managing multiple deployment environments.
- Working with Git, GitHub, YAML, and ARM templates.

---

## Author

**Manthan Bari**

Data Engineer | Azure | Databricks | PySpark | SQL

GitHub: [manthanbari98](https://github.com/manthanbari98)

Project Repository: [NWind End-to-End Data Engineering & CI/CD Pipeline](https://github.com/manthanbari98/NWind-end-to-end-CICD-pipeline)

---
