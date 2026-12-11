from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("NullValues").getOrCreate()

data = [
    (1, None),
    (2, "Piyush")
]

df = spark.createDataFrame(data, ["id", "name"])

df.fillna("Unknown").show()

spark.stop()
