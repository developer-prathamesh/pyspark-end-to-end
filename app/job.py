from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("ECS PySpark").getOrCreate()

df = spark.read.csv("s3://pyspark-input-bucket-123/input/data.csv", header=True)

df_filtered = df.filter(df["Subscription Date"] > "2020-08-24")

df_filtered.write.mode("overwrite").csv("s3://pyspark-output-bucket-123/output/")

spark.stop();
