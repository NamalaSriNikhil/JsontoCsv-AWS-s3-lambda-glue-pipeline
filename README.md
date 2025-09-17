# JsontoCsv-AWS-s3-lambda-glue-pipeline

# AWS S3 → Lambda → Glue ETL Pipeline

This project demonstrates an **event-driven ETL pipeline** on AWS.
It shows how to automatically process nested JSON files as soon as they land in Amazon S3, flatten the data using AWS Glue (PySpark), and store the transformed output back in S3 in a query-friendly format.

---

## Architecture

1. **Amazon S3 (Source Bucket)**

   * A nested JSON file is uploaded here.
   * The upload event triggers an AWS Lambda function.

2. **AWS Lambda**

   * Invoked on each `PUT` event in the source bucket.
   * Starts a Glue ETL job and passes the file path and bucket as parameters.

3. **AWS Glue (ETL Job)**

   * PySpark job reads the nested JSON.
   * Recursively flattens complex structures (arrays, structs).
   * Converts the data into CSV format.
   * Writes the flattened file to the destination bucket.

4. **Amazon S3 (Destination Bucket)**

   * Stores the final transformed CSV output.
   * Ready for downstream analytics tools.

5. **Monitoring & Permissions**

   * IAM roles grant required permissions for S3, Lambda, Glue, and CloudWatch.
   * Logs available in CloudWatch for troubleshooting.

---

## Features

* **Serverless and event-driven**: no manual job triggering.
* **Automatic flattening** of nested JSON into a tabular structure.
* **End-to-end automation**: raw → processed in one pipeline.
* **Cost-efficient**: uses serverless components (Lambda, Glue).
* **Scalable**: handles small to moderately large JSON files.

---

## Project Structure

```bash
├── glue-job-script.py       # PySpark script for flattening and transformation
├── lambda_function.py       # AWS Lambda handler (invokes Glue job)
├── input-sample.json        # Example nested JSON file
├── output-sample.csv        # Example flattened output
└── README.md                # Documentation
```

---

## Deployment Steps

### 1. Create S3 Buckets

* Source bucket: `source-demo-json-nikhil`
* Destination bucket: `destination-demo-json-nikhil`

### 2. Deploy Lambda

* Create a Lambda function using `lambda_function.py`.
* Configure S3 trigger (on `ObjectCreated:Put`).
* Grant permissions for S3, Glue, and CloudWatch.

### 3. Create Glue Job

* Upload `glue-job-script.py` to S3 or inline script.
* Configure a Glue job with IAM role and required resources.
* Ensure the script reads from source bucket and writes to destination bucket.

### 4. IAM Permissions

* Lambda IAM Role needs:

  * `s3:GetObject`
  * `glue:StartJobRun`

### 5. Test

* Upload a sample JSON file to the source bucket.
* Lambda triggers → Glue job runs → Flattened CSV appears in destination bucket.

---

## Example Input / Output

**Input (nested JSON):**

```json
{
  "firstname": "Nikhil",
  "lastname": "Namala",
  "age": 25,
  "address": {
    "streetAddress": "1234 Main",
    "gender": "male",
    "state": "CA"
  },
  "phoneNumber": [
    {
      "type": "home",
      "number": "310-555-1234"
    },
    {
      "type": "fax",
      "number": "310-555-5678"
    },
    {
      "type": "rent",
      "number": "410-555-1234"
    }
  ]
}
```

**Output (flattened CSV):**

```csv
address_gender,address_state,address_streetAddress,age,firstname,lastname,phoneNumber_number,phoneNumber_type
male,CA,1234 Main,25,Nikhil,Namala,310-555-1234,home
male,CA,1234 Main,25,Nikhil,Namala,310-555-5678,fax
male,CA,1234 Main,25,Nikhil,Namala,410-555-1234,rent
```

---

## Tech Stack

* **AWS S3**
* **AWS Lambda**
* **AWS Glue (PySpark)**
* **IAM** for security
* **CloudWatch** for logging

