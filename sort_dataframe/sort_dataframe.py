from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("SortDF").getOrCreate()

data = [
    ("Piyush", 50000),
    ("Amit", 70000),
    ("Rahul", 60000)
]

df = spark.createDataFrame(data, ["name", "salary"])

df.orderBy("salary", ascending=False).show()

spark.stop()
