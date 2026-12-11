from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("SelectColumns").getOrCreate()

data = [
    (1, "Piyush", 50000)
]

df = spark.createDataFrame(data, ["id", "name", "salary"])

df.select("name", "salary").show()

spark.stop()
