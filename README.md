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

## Project Structure

```bash
├── glue-job-script.py       # PySpark script for flattening and transformation
├── lambda_function.py       # AWS Lambda handler (invokes Glue job)
├── input-sample.json        # Example nested JSON file
├── output-sample.csv        # Example flattened output
└── README.md                # Documentation
```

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

