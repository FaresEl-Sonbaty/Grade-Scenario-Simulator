import argparse, csv

def weighted_gpa(rows):
    total_credits = sum(float(row["credits"]) for row in rows)
    total_points = sum(float(row["credits"]) * float(row["grade"]) for row in rows)
    return round(total_points / total_credits, 2)

def scenario(path, future_credits, future_grade):
    with open(path, newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    current = weighted_gpa(rows)
    rows.append({"course": "Future", "credits": str(future_credits), "grade": str(future_grade)})
    return {"current": current, "scenario": weighted_gpa(rows)}

def main():
    parser = argparse.ArgumentParser(description="Simulate German-scale GPA scenarios.")
    parser.add_argument("csv_path")
    parser.add_argument("--future-credits", type=float, required=True)
    parser.add_argument("--future-grade", type=float, required=True)
    args = parser.parse_args()
    result = scenario(args.csv_path, args.future_credits, args.future_grade)
    print(f"Current GPA: {result['current']:.2f} | Scenario GPA: {result['scenario']:.2f}")

if __name__ == "__main__":
    main()
