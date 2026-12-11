from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("CreateDF").getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

data = [
    (1, "Piyush", 50000),
    (2, "Amit", 60000),
    (3, "Rahul", 55000)
]

columns = ["id", "name", "salary"]

df = spark.createDataFrame(data, columns)

df.show()

spark.stop()
