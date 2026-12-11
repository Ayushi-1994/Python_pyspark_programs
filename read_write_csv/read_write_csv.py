from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("CSV").getOrCreate()

df = spark.read.csv(
    "employees.csv",
    header=True,
    inferSchema=True
)

df.show()

df.write.mode("overwrite").csv(
    "output_data"
)

spark.stop()
