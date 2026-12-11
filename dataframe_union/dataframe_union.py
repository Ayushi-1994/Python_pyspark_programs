from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("UnionDF").getOrCreate()

df1 = spark.createDataFrame(
    [(1, "Piyush")],
    ["id", "name"]
)

df2 = spark.createDataFrame(
    [(2, "Amit")],
    ["id", "name"]
)

df1.union(df2).show()

spark.stop()
