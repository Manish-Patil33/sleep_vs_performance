import pandas as pd
import numpy as np

def generate_sleep_data(n=200, seed=42):
    np.random.seed(seed)
    sleep_hours = np.random.normal(6.5, 1.2, n).clip(3, 10)
    study_hours = np.random.normal(3, 1, n).clip(0, 7)
    performance_score = (
        50 + (sleep_hours * 5) + (study_hours * 3) + np.random.normal(0, 10, n)
    ).clip(0, 100)

    data = pd.DataFrame({
        'SleepHours': sleep_hours.round(2),
        'StudyHours': study_hours.round(2),
        'Performance': performance_score.round(2)
    })
    data.to_csv('data/student_sleep.csv', index=False)
    print("✅ Data generated and saved to data/student_sleep.csv")

if __name__ == "__main__":
    generate_sleep_data()
