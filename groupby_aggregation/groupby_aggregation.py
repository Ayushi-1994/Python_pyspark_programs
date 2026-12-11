from pyspark.sql import SparkSession
from pyspark.sql.functions import sum

spark = SparkSession.builder.appName("GroupBy").getOrCreate()

data = [
    ("IT", 50000),
    ("IT", 60000),
    ("HR", 45000)
]

df = spark.createDataFrame(data, ["department", "salary"])

df.groupBy("department").agg(
    sum("salary").alias("total_salary")
).show()

spark.stop()
