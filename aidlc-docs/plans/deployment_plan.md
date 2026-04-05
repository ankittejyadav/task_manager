# Deployment Plan — AWS CloudFormation

**Objective:** Deploy the Flask Task Manager backend on AWS using CloudFormation. Generate the template, deployment guide, and validate the output.

## Architecture Decision

The Flask app is a simple, stateless API (in-memory storage). For a clean, cost-effective AWS deployment:

- **AWS Elastic Beanstalk** — managed platform for Python/Flask apps, handles EC2, load balancing, scaling, and health monitoring via CloudFormation.
- **Networking** — VPC with public subnets for the application.
- **Security** — Security group restricting inbound to port 80 (HTTP).

**Decisions:** Elastic Beanstalk confirmed. In-memory storage acceptable for now.

## Pre-requisites

- AWS account with permissions to create CloudFormation stacks, Elastic Beanstalk environments, EC2 instances, VPCs, and IAM roles
- AWS CLI installed and configured with valid credentials
- Application source code zipped and uploaded to an S3 bucket (or deployed via EB CLI)
- Python 3.9+ runtime on the Elastic Beanstalk platform

## Steps

- [x] **Step 1: Create the DEPLOYMENT/ folder**
  Set up the output directory.

- [x] **Step 2: Generate `cloudformation-template.yaml`**
  Create the CloudFormation template with:
  - VPC with public subnet
  - Security group (inbound HTTP port 80)
  - Elastic Beanstalk Application and Environment (Python platform)
  - IAM instance profile and service role for Elastic Beanstalk
  - Output the environment URL
  Keep the template clean, well-commented, and explainable.

- [x] **Step 3: Generate `deployment-guide.md`**
  Document:
  - Pre-requisites (AWS account, CLI, permissions)
  - Step-by-step deployment instructions
  - How to package and upload the Flask app
  - How to create/update the CloudFormation stack
  - How to verify the deployment
  - Cleanup instructions

- [x] **Step 4: Create validation plan**
  Define what to validate:
  - CloudFormation template syntax (aws cloudformation validate-template)
  - Template linting (cfn-lint if available)
  - Logical review of resource dependencies and configurations
  - Verify all required parameters and outputs are present

- [x] **Step 5: Execute validation and generate report**
  Run all validation checks and document results in `DEPLOYMENT/validation-report.md`.

- [x] **Step 6: Fix issues and update validation report**
  Review the validation report, fix any identified issues in the template, re-validate, and update the report.
