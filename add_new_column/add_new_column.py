from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName("AddColumn").getOrCreate()

data = [
    (1, "Piyush", 50000)
]

df = spark.createDataFrame(data, ["id", "name", "salary"])

df = df.withColumn("bonus", col("salary") * 0.10)

df.show()

spark.stop()
