# Serverless Resume Analyzer (AWS)

This project uploads resumes to Amazon S3, extracts text using Amazon Textract,
processes it with AWS Lambda, and stores results in DynamoDB.
CI/CD is implemented using GitHub, CodeBuild, and CodePipeline.

## Services Used
- AWS Lambda
- Amazon S3
- Amazon Textract
- DynamoDB
- CodeBuild
- CodePipeline

## Flow
1. Resume uploaded to S3
2. Lambda triggered automatically
3. Textract extracts text
4. Data stored in DynamoDB