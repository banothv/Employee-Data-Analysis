
import pandas as pd
from pathlib import Path


class EmployeeDataAnalyzer:

    def __init__(self, file_path):
        self.file_path = Path(file_path)
        self.df = None

    # Load employee CSV dataset
    def load_data(self):
        try:
            self.df = pd.read_csv(self.file_path)

            required_columns = [
                "employee_id", "name", "age", "gender",
                "department", "designation", "salary",
                "experience"
            ]

            missing = set(required_columns) - set(self.df.columns)

            if missing:
                raise ValueError(
                    f"Missing columns: {', '.join(sorted(missing))}"
                )

            self.df["salary"] = pd.to_numeric(
                self.df["salary"], errors="raise"
            )

            print("\nEmployee dataset loaded successfully!")
            print("Total employees:", len(self.df))

        except FileNotFoundError:
            print("Error: Employee CSV file not found.")
            raise

        except (ValueError, pd.errors.ParserError) as error:
            print("Error while reading dataset:", error)
            raise

    # Display complete employee data
    def display_data(self):
        print("\n========== EMPLOYEE DETAILS ==========")
        print(self.df.to_string(index=False))

    # Calculate average salary
    def average_salary(self):
        avg = self.df["salary"].mean()

        print("\n========== AVERAGE SALARY ==========")
        print(f"Average Salary: Rs. {avg:,.2f}")

        return avg

    # Count employees in each department
    def department_count(self):
        result = self.df["department"].value_counts()

        print("\n========== DEPARTMENT COUNT ==========")
        print(result.to_string())

        return result

    # Filter employees above salary threshold
    def filter_salary(self, threshold):
        result = self.df[
            self.df["salary"] > threshold
        ]

        print("\n========== HIGH SALARY EMPLOYEES ==========")
        print(result.to_string(index=False))

        return result

    # Export filtered employees
    def export_high_salary(self, result):
        output_dir = Path("output")
        output_dir.mkdir(exist_ok=True)

        result.to_csv(
            output_dir / "high_salary_employees.csv",
            index=False
        )

        print("\nHigh salary employees exported successfully!")

    # Export department summary
    def export_department_summary(self):
        summary = (
            self.df.groupby("department")
            .agg(
                employee_count=("employee_id", "count"),
                average_salary=("salary", "mean"),
                total_salary=("salary", "sum")
            )
            .reset_index()
        )

        output_dir = Path("output")
        output_dir.mkdir(exist_ok=True)

        summary.to_csv(
            output_dir / "department_summary.csv",
            index=False
        )

        print("Department summary exported successfully!")

    # Generate salary chart
    def salary_chart(self):
        import matplotlib.pyplot as plt

        average = (
            self.df.groupby("department")["salary"].mean()
        )

        average.plot(
            kind="bar",
            title="Average Salary by Department",
            xlabel="Department",
            ylabel="Average Salary (Rs.)"
        )

        plt.xticks(rotation=0)
        plt.tight_layout()
        plt.savefig("output/salary_chart.png")
        plt.show()

        print("Salary chart saved successfully!")
