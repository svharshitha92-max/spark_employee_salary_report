from pyspark.sql import SparkSession
from pyspark.sql.functions import max, avg, col

def main():
    # Create Spark session
    spark = SparkSession.builder \
        .appName("Employee Salary Report") \
        .master("local[*]") \
        .getOrCreate()
    
    # Read employees.csv file
    employees_df = spark.read \
        .option("header", "true") \
        .option("inferSchema", "true") \
        .csv("employees.csv")
    
    print("All Employees:")
    employees_df.show()
    
    # Operation 1: Find highest salary in each department
    print("Highest Salary in Each Department:")
    max_salary_by_dept = employees_df.groupBy("dept") \
        .agg(max("salary").alias("max_salary")) \
        .orderBy("dept")
    max_salary_by_dept.show()
    
    # Operation 2: Calculate average salary of the company
    print("Average Salary of the Company:")
    avg_salary = employees_df.agg(avg("salary").alias("avg_salary"))
    avg_salary.show()
    
    # Operation 3: Filter employees earning > 50,000
    print("Employees Earning > 50,000:")
    high_earners = employees_df.filter(col("salary") > 50000)
    high_earners.show()
    
    # Stop Spark session
    spark.stop()

if __name__ == "__main__":
    main()