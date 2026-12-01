
from employee import EmployeeDataAnalyzer


def main():

    print("=" * 50)
    print("       EMPLOYEE DATA ANALYSIS SYSTEM")
    print("=" * 50)

    file_path = "dataset/employees.csv"

    # Create object
    analyzer = EmployeeDataAnalyzer(file_path)

    try:
        # 1. Load dataset
        analyzer.load_data()

        # 2. Display employee details
        analyzer.display_data()

        # 3. Calculate average salary
        analyzer.average_salary()

        # 4. Department-wise employee count
        analyzer.department_count()

        # 5. Get salary threshold from user
        threshold = float(
            input("\nEnter salary threshold (Rs.): ")
        )

        # 6. Filter employees
        high_salary = analyzer.filter_salary(threshold)

        # 7. Export high salary employees
        analyzer.export_high_salary(high_salary)

        # 8. Export department summary
        analyzer.export_department_summary()

        # 9. Generate salary chart
        analyzer.salary_chart()

        print("\nProject completed successfully!")

    except (FileNotFoundError, ValueError) as error:
        print("\nProject stopped:", error)

    except Exception as error:
        print("\nUnexpected error:", error)


if __name__ == "__main__":
    main()
