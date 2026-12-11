from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("FilterRows").getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

data = [
    (1, "Piyush", 50000),
    (2, "Amit", 65000),
    (3, "Rahul", 70000)
]

df = spark.createDataFrame(data, ["id", "name", "salary"])

df.filter(df.salary > 60000).show()

spark.stop()
