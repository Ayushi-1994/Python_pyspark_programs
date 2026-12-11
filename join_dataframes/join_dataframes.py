from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("JoinDF").getOrCreate()

employees = [
    (1, "Piyush"),
    (2, "Amit")
]

departments = [
    (1, "IT"),
    (2, "HR")
]

emp_df = spark.createDataFrame(employees, ["id", "name"])
dep_df = spark.createDataFrame(departments, ["id", "department"])

emp_df.join(dep_df, "id", "inner").show()

spark.stop()
