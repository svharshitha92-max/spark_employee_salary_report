# Employee Salary Report with Apache Spark

This project processes employee salary data using Apache Spark to perform the following operations:

1. Find the highest salary in each department
2. Calculate the average salary of the company
3. Filter employees earning more than 50,000

## Prerequisites

- Scala 2.12.x
- Apache Spark 3.0.0
- SBT (Scala Build Tool)

## Project Structure

```
├── build.sbt                 # Project dependencies
├── employees.csv             # Sample employee data
└── src/
    └── main/
        └── scala/
            └── EmployeeSalaryReport.scala  # Main application
```

## How to Run

1. Compile the project:
   ```
   sbt compile
   ```

2. Run the application:
   ```
   sbt run
   ```

## Expected Output

The application will display:
- All employees
- Highest salary in each department
- Average salary of the company
- Employees earning more than 50,000

## Custom Data

To use your own employee data, replace the `employees.csv` file with your data, ensuring it has the columns:
- emp_id
- dept
- salary