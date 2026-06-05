import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from grade_scenario_simulator import scenario
result = scenario(Path(__file__).resolve().parents[1] / "data" / "current_grades.csv", 6, 1.3)
assert result["current"] == 2.0
assert result["scenario"] == 1.82
print("2 checks passed")
