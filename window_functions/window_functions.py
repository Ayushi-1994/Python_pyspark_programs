from pyspark.sql import SparkSession
from pyspark.sql.window import Window
from pyspark.sql.functions import row_number

spark = SparkSession.builder.appName("WindowFunctions").getOrCreate()

data = [
    ("IT", "Piyush", 50000),
    ("IT", "Amit", 60000),
    ("HR", "Rahul", 45000)
]

df = spark.createDataFrame(
    data,
    ["department", "name", "salary"]
)

window_spec = Window.partitionBy(
    "department"
).orderBy("salary")

df.withColumn(
    "row_num",
    row_number().over(window_spec)
).show()

spark.stop()
