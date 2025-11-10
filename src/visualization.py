import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def visualize_data(file_path='data/student_sleep.csv'):
    df = pd.read_csv(file_path)
    sns.set(style='whitegrid')

    # Histogram of sleep
    plt.figure()
    sns.histplot(df['SleepHours'], kde=True)
    plt.title("Distribution of Sleep Hours")
    plt.xlabel("Sleep Hours")
    plt.ylabel("Frequency")
    plt.show()

    # Scatterplot: Sleep vs Performance
    plt.figure()
    sns.scatterplot(x='SleepHours', y='Performance', data=df)
    plt.title("Sleep Duration vs Performance")
    plt.xlabel("Sleep Hours")
    plt.ylabel("Performance (%)")
    plt.show()

    # Correlation heatmap
    plt.figure()
    sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
    plt.title("Correlation Matrix")
    plt.show()

if __name__ == "__main__":
    visualize_data()
