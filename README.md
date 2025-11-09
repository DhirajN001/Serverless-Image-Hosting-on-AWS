# AWS EC2 – S3 – Lambda Integration Project

## 🎯 Objective
To build an event-driven web application using AWS services like EC2, S3, Lambda, and CloudWatch.

## 🧩 Services Used
- **EC2** – Host website using Apache
- **S3** – Store image and trigger events
- **Lambda** – Process S3 upload event
- **CloudWatch** – Monitor Lambda logs
- **IAM** – Secure access permissions

## ⚙️ Project Flow
1. User uploads image to S3 bucket  
2. S3 triggers Lambda function  
3. Lambda logs event in CloudWatch  
4. EC2 website displays image from S3  

## 💻 Technologies
AWS, Python, HTML, Apache Web Server

## 📸 Output
![Website Screenshot](https://dhiraj-upload-bucket.s3.ap-south-1.amazonaws.com/dhiraj.jpg)

## 📚 Learnings
- Integration of AWS services  
- Event-driven architecture  
- Serverless automation with Lambda
