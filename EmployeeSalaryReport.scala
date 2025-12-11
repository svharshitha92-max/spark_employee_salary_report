import org.apache.spark.sql.{SparkSession, DataFrame}
import org.apache.spark.sql.functions._

object EmployeeSalaryReport {
  def main(args: Array[String]): Unit = {
    // Create Spark session
    val spark = SparkSession.builder()
      .appName("Employee Salary Report")
      .master("local[*]")
      .getOrCreate()
    
    import spark.implicits._
    
    // Read employees.csv file
    val employeesDF = spark.read
      .option("header", "true")
      .option("inferSchema", "true")
      .csv("employees.csv")
    
    println("All Employees:")
    employeesDF.show()
    
    // Operation 1: Find highest salary in each department
    println("Highest Salary in Each Department:")
    val maxSalaryByDept = employeesDF.groupBy("dept")
      .agg(max("salary").as("max_salary"))
      .orderBy("dept")
    maxSalaryByDept.show()
    
    // Operation 2: Calculate average salary of the company
    println("Average Salary of the Company:")
    val avgSalary = employeesDF.agg(avg("salary").as("avg_salary"))
    avgSalary.show()
    
    // Operation 3: Filter employees earning > 50,000
    println("Employees Earning > 50,000:")
    val highEarners = employeesDF.filter($"salary" > 50000)
    highEarners.show()
    
    // Stop Spark session
    spark.stop()
  }
}