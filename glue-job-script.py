import sys
from awsglue.utils import getResolvedOptions
from pyspark.sql.functions import *
from pyspark.sql.types import *
from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

def read_nested_json(df):
    column_list = []
    for column_name in df.schema.names:
        if isinstance(df.schema[column_name].dataType, ArrayType):
            df = df.withColumn(column_name, explode(column_name))
            column_list.append(col(column_name))
        elif isinstance(df.schema[column_name].dataType, StructType):
            for field in df.schema[column_name].dataType.fields:
                column_list.append(col(f"{column_name}.{field.name}").alias(f"{column_name}_{field.name}"))
        else:
            column_list.append(col(column_name))
    df = df.select(*column_list)
    return df

def flatten(df):
    read_nested_json_flag = True
    while read_nested_json_flag:
        df = read_nested_json(df)
        read_nested_json_flag = False
        for column_name in df.schema.names:
            if isinstance(df.schema[column_name].dataType, (ArrayType, StructType)):
                read_nested_json_flag = True
                break
    return df

def main():
    # Expected parameters: VAL1 (file name), VAL2 (bucket name)
    args = getResolvedOptions(sys.argv, ["VAL1", "VAL2"])
    file_name = args["VAL1"]
    bucket_name = args["VAL2"]
    print("Bucket Name:", bucket_name)
    print("File Name:", file_name)

    input_file_path = f"s3a://{bucket_name}/{file_name}"
    print("Input File Path:", input_file_path)

    df = spark.read.option("multiline", True).option("inferSchema", True).json(input_file_path)
    df1 = flatten(df)

    output_path = f"s3a://destination-demo-json-nikhil/{file_name.split('.')[0]}"
    df1.coalesce(1).write.format("csv").option("header", "true").save(output_path)

main()
