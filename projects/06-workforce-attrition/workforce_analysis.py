"""Synthetic workforce attrition analysis; descriptive demo only."""
import numpy as np
import pandas as pd

def build_data(seed=18, n=500):
    rng = np.random.default_rng(seed)
    departments = np.array(["Operations", "Sales", "Finance", "Technology", "HR"])
    tenure = rng.integers(1, 121, n)
    overtime = rng.choice(["Yes", "No"], n, p=[0.32, 0.68])
    dept = rng.choice(departments, n)
    # Synthetic outcome only; not a real-world causal model.
    probability = np.clip(0.08 + (tenure < 18) * 0.12 + (overtime == "Yes") * 0.10, 0.03, 0.55)
    left = rng.random(n) < probability
    return pd.DataFrame({"employee_id": [f"E{i:04d}" for i in range(n)], "department": dept, "tenure_months": tenure, "overtime": overtime, "left_company": left})

def rate_table(df, by):
    return (df.groupby(by, observed=True)
              .agg(headcount=("employee_id", "count"), leavers=("left_company", "sum"), avg_tenure_months=("tenure_months", "mean"))
              .assign(attrition_rate=lambda x: x["leavers"] / x["headcount"])
              .round(3).sort_values("attrition_rate", ascending=False))

if __name__ == "__main__":
    employees = build_data()
    employees["tenure_band"] = pd.cut(employees["tenure_months"], [0, 12, 24, 60, 120], labels=["0-12m", "13-24m", "25-60m", "61-120m"])
    print("OVERALL")
    print({"headcount": len(employees), "leavers": int(employees.left_company.sum()), "attrition_rate": round(employees.left_company.mean(), 3)})
    print("\nBY DEPARTMENT")
    print(rate_table(employees, "department"))
    print("\nBY TENURE BAND")
    print(rate_table(employees, "tenure_band"))
    print("\nBY OVERTIME")
    print(rate_table(employees, "overtime"))
