# Deployment Guide — Task Manager API on AWS

## Pre-requisites

1. **AWS Account** with permissions to create:
   - CloudFormation stacks
   - Elastic Beanstalk applications and environments
   - EC2 instances, VPCs, subnets, security groups
   - IAM roles and instance profiles
   - S3 buckets (for application source)

2. **AWS CLI** installed and configured:
   ```bash
   aws configure
   # Provide: Access Key ID, Secret Access Key, Region, Output format
   ```

3. **Python 3.9+** installed locally (for testing before deployment)

4. **Application dependencies**: Flask must be listed in a `requirements.txt` file

## Step 1: Prepare the Application Package

Create a `requirements.txt` in the project root (`taskManager/` parent directory):

```
flask
```

Create a zip bundle containing the application code:

```bash
cd /workshop
zip -r task-manager-app.zip taskManager/ requirements.txt
```

The zip should contain:
```
task-manager-app.zip
├── requirements.txt
├── taskManager/
│   ├── __init__.py
│   ├── task.py
│   ├── task_service.py
│   └── app.py
```

## Step 2: Upload the Application to S3

Create an S3 bucket (if not already existing) and upload the zip:

```bash
# Create bucket (use a globally unique name)
aws s3 mb s3://your-task-manager-deploy-bucket --region us-east-1

# Upload the application bundle
aws s3 cp task-manager-app.zip s3://your-task-manager-deploy-bucket/task-manager-app.zip
```

## Step 3: Deploy the CloudFormation Stack

```bash
aws cloudformation create-stack \
  --stack-name task-manager-stack \
  --template-body file://DEPLOYMENT/cloudformation-template.yaml \
  --parameters \
    ParameterKey=S3BucketName,ParameterValue=your-task-manager-deploy-bucket \
    ParameterKey=S3KeyName,ParameterValue=task-manager-app.zip \
    ParameterKey=InstanceType,ParameterValue=t3.micro \
  --capabilities CAPABILITY_NAMED_IAM \
  --region us-east-1
```

**Note:** `CAPABILITY_NAMED_IAM` is required because the template creates named IAM roles.

## Step 4: Monitor Stack Creation

```bash
# Watch stack events
aws cloudformation describe-stack-events \
  --stack-name task-manager-stack \
  --region us-east-1

# Wait for completion
aws cloudformation wait stack-create-complete \
  --stack-name task-manager-stack \
  --region us-east-1
```

## Step 5: Get the Application URL

```bash
aws cloudformation describe-stacks \
  --stack-name task-manager-stack \
  --query "Stacks[0].Outputs[?OutputKey=='ApplicationURL'].OutputValue" \
  --output text \
  --region us-east-1
```

## Step 6: Verify the Deployment

Test the API endpoints using the URL from Step 5:

```bash
APP_URL=$(aws cloudformation describe-stacks \
  --stack-name task-manager-stack \
  --query "Stacks[0].Outputs[?OutputKey=='ApplicationURL'].OutputValue" \
  --output text --region us-east-1)

# Create a task
curl -X POST http://$APP_URL/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Test task", "description": "Deployed on AWS"}'

# List all tasks
curl http://$APP_URL/api/tasks
```

## Updating the Application

To deploy a new version:

1. Create a new zip bundle with updated code
2. Upload to S3 (same or new key)
3. Update the stack:

```bash
aws cloudformation update-stack \
  --stack-name task-manager-stack \
  --template-body file://DEPLOYMENT/cloudformation-template.yaml \
  --parameters \
    ParameterKey=S3BucketName,ParameterValue=your-task-manager-deploy-bucket \
    ParameterKey=S3KeyName,ParameterValue=task-manager-app-v2.zip \
    ParameterKey=InstanceType,ParameterValue=t3.micro \
  --capabilities CAPABILITY_NAMED_IAM \
  --region us-east-1
```

## Cleanup

To delete all resources and avoid ongoing charges:

```bash
# Delete the CloudFormation stack
aws cloudformation delete-stack \
  --stack-name task-manager-stack \
  --region us-east-1

# Wait for deletion
aws cloudformation wait stack-delete-complete \
  --stack-name task-manager-stack \
  --region us-east-1

# Optionally remove the S3 bucket
aws s3 rm s3://your-task-manager-deploy-bucket --recursive
aws s3 rb s3://your-task-manager-deploy-bucket
```

## Notes

- **Storage:** This deployment uses in-memory storage. Task data does not persist across application restarts or deployments.
- **Environment type:** SingleInstance (no load balancer) to keep costs minimal for MVP.
- **Security:** HTTP only. For production, add HTTPS via an ACM certificate and load balancer.
