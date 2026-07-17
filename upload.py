import boto3
import os
import mimetypes
import json
import sys
from botocore.exceptions import ClientError

# ==========================
# CONFIGURATION
# ==========================

BUCKET_NAME = "pranav-project2-static-163114508321"
REGION = "ap-south-1"
WEBSITE_FOLDER = "website"

# ==========================
# CREATE S3 CLIENT
# ==========================

s3 = boto3.client("s3", region_name=REGION)

# ==========================
# CREATE BUCKET
# ==========================

try:
    s3.create_bucket(
        Bucket=BUCKET_NAME,
        CreateBucketConfiguration={
            "LocationConstraint": REGION
        }
    )
    print(f"✅ Bucket '{BUCKET_NAME}' created successfully.")

except ClientError as e:
    error = e.response["Error"]["Code"]

    if error == "BucketAlreadyOwnedByYou":
        print(f"ℹ️ Bucket '{BUCKET_NAME}' already exists and is owned by you.")

    elif error == "BucketAlreadyExists":
        print("❌ Bucket name already exists globally.")
        print("Choose another unique bucket name.")
        sys.exit()

    else:
        print("❌ Error creating bucket:")
        print(e)
        sys.exit()

# ==========================
# ENABLE STATIC WEBSITE HOSTING
# ==========================

try:
    s3.put_bucket_website(
        Bucket=BUCKET_NAME,
        WebsiteConfiguration={
            "IndexDocument": {
                "Suffix": "index.html"
            },
            "ErrorDocument": {
                "Key": "index.html"
            }
        }
    )

    print("✅ Static Website Hosting Enabled")

except ClientError as e:
    print("❌ Failed to enable Static Website Hosting")
    print(e)
    sys.exit()

# ==========================
# UPLOAD WEBSITE FILES
# ==========================

print("\nUploading files...\n")

for root, dirs, files in os.walk(WEBSITE_FOLDER):
    for file in files:

        local_path = os.path.join(root, file)

        s3_path = os.path.relpath(local_path, WEBSITE_FOLDER).replace("\\", "/")

        content_type = mimetypes.guess_type(local_path)[0]

        if content_type is None:
            content_type = "application/octet-stream"

        try:
            s3.upload_file(
                local_path,
                BUCKET_NAME,
                s3_path,
                ExtraArgs={
                    "ContentType": content_type
                }
            )

            print(f"✅ Uploaded: {s3_path}")

        except ClientError as e:
            print(f"❌ Failed to upload {s3_path}")
            print(e)

# ==========================
# APPLY PUBLIC BUCKET POLICY
# ==========================

bucket_policy = {
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "PublicRead",
            "Effect": "Allow",
            "Principal": "*",
            "Action": "s3:GetObject",
            "Resource": f"arn:aws:s3:::{BUCKET_NAME}/*"
        }
    ]
}

try:
    s3.put_bucket_policy(
        Bucket=BUCKET_NAME,
        Policy=json.dumps(bucket_policy)
    )

    print("\n✅ Bucket Policy Applied")

except ClientError as e:
    print("❌ Failed to apply bucket policy")
    print(e)
    sys.exit()

# ==========================
# WEBSITE URL
# ==========================

print("\n===================================")
print("🎉 WEBSITE DEPLOYED SUCCESSFULLY")
print("===================================")

print(
    f"http://{BUCKET_NAME}.s3-website.{REGION}.amazonaws.com"
)