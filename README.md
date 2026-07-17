# ☁️ AWS SDK Static Website Hosting Automation

A cloud automation project that uses the **AWS SDK for Python (Boto3)** to automatically provision and configure **Amazon S3 Static Website Hosting**. With a single Python script, the project creates an S3 bucket, enables static website hosting, uploads website files, applies the required configurations, and deploys a fully functional static website.

This project demonstrates **Infrastructure Automation using AWS SDK (Boto3)** instead of manually configuring resources through the AWS Management Console.

---

## 🚀 Live Demo

**Hosted on Amazon S3 Static Website Hosting**

```
http://pranav-project2-static-163114508321.s3-website.ap-south-1.amazonaws.com/
```

---

# 📸 Screenshots

## Python Automation Script
## Live Website
![Bucket](output.png)



# ✨ Features

- Automatic S3 Bucket Creation
- Static Website Hosting Configuration
- Automatic HTML, CSS & JS Upload
- Public Read Access Configuration
- Bucket Policy Automation
- Index & Error Document Configuration
- AWS SDK (Boto3) Automation
- One-Click Deployment
- Fast Website Publishing
- Reusable Deployment Script

---

# 🏗 Architecture

```
Python Script (Boto3)
         │
         ▼
Amazon S3 Bucket
         │
         ▼
Enable Static Website Hosting
         │
         ▼
Upload Website Files
         │
         ▼
Configure Bucket Policy
         │
         ▼
Public Website URL
```

---

# ☁️ AWS Services Used

- Amazon S3
- AWS SDK for Python (Boto3)
- AWS IAM

---

# 💻 Tech Stack

## Programming Language

- Python

## AWS SDK

- Boto3

## Frontend

- HTML5
- CSS3
- JavaScript

## Cloud

- Amazon S3
- AWS IAM

---

# 📁 Project Structure

```
AWS-Static-Website-Hosting-Automation
│
├── website
│   ├── index.html
│   ├── style.css
│   ├── script.js
│   └── assets
│
├── automation
│   ├── upload.py
│   ├── create_bucket.py
│   └── requirements.txt
│
├── screenshots
│   ├── script.png
│   ├── bucket-created.png
│   ├── static-hosting.png
│   ├── upload-files.png
│   └── live-website.png
│
└── README.md
```

---

# ⚙️ Automation Workflow

1. Create an Amazon S3 bucket.
2. Enable Static Website Hosting.
3. Configure Index and Error documents.
4. Upload website files.
5. Apply Bucket Policy.
6. Make website publicly accessible.
7. Display the website endpoint.

---

# 🚀 Deployment

The deployment process is completely automated using Python and Boto3.

The script performs the following tasks:

- Creates an Amazon S3 bucket.
- Enables Static Website Hosting.
- Uploads website files.
- Configures public access.
- Generates the website endpoint.

No manual AWS Console configuration is required after running the script.

---

# 🔐 IAM Permissions

The IAM user or role requires:

- s3:CreateBucket
- s3:PutBucketWebsite
- s3:PutBucketPolicy
- s3:PutObject
- s3:GetObject
- s3:ListBucket
- s3:DeleteObject

---

# 📦 Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AWS-Static-Website-Hosting-Automation.git
```

Navigate to the project

```bash
cd AWS-Static-Website-Hosting-Automation
```

Install dependencies

```bash
pip install -r requirements.txt
```

Configure AWS credentials

```bash
aws configure
```

Run the deployment script

```bash
python upload.py
```

After successful execution, the script prints the S3 Static Website URL.

---

# 🔮 Future Improvements

- Custom Domain Integration
- HTTPS using Amazon CloudFront
- Route 53 DNS Automation
- SSL Certificate Automation
- Automatic Cache Invalidation
- CI/CD with GitHub Actions
- Website Versioning
- Rollback Support
- Multi-Region Deployment
- Automatic Website Updates
- Infrastructure as Code using AWS CloudFormation
- Terraform Support

---

# 👨‍💻 Author

**Pranav Chopade**

---

# ⭐ Support

If you found this project useful, please consider giving it a **⭐ Star** on GitHub.
