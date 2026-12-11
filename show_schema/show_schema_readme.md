Show Schema

Purpose

Display DataFrame structure and data types.

Why Schema?

Schema tells Spark:
- Column names
- Data types
- Nullable values

Function Used

printSchema()

Example Output

root
 |-- id: long
 |-- name: string
 |-- salary: long

Use Cases

- Data validation
- Debugging
- Data quality checks
