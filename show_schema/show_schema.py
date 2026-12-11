from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Schema").getOrCreate()

data = [(1, "Piyush", 50000)]

df = spark.createDataFrame(data, ["id", "name", "salary"])

df.printSchema()

spark.stop()
