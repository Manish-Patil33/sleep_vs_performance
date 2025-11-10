import pandas as pd
from scipy import stats

def hypothesis_tests(file_path='data/student_sleep.csv'):
    df = pd.read_csv(file_path)

    # Correlation
    corr, p_corr = stats.pearsonr(df['SleepHours'], df['Performance'])
    print(f"🔹 Correlation: {corr:.3f} (p = {p_corr:.4f})")

    # T-test between low and high sleep groups
    median_sleep = df['SleepHours'].median()
    low_sleep = df[df['SleepHours'] < median_sleep]['Performance']
    high_sleep = df[df['SleepHours'] >= median_sleep]['Performance']

    t_stat, p_val = stats.ttest_ind(low_sleep, high_sleep)
    print(f"🔹 T-test: t = {t_stat:.3f}, p = {p_val:.4f}")

    # ANOVA test
    df['SleepGroup'] = pd.cut(df['SleepHours'], bins=[0,5,7,10], labels=['Low','Medium','High'])
    groups = [df[df['SleepGroup']==g]['Performance'] for g in df['SleepGroup'].unique()]
    f_stat, p_anova = stats.f_oneway(*groups)
    print(f"🔹 ANOVA: F = {f_stat:.3f}, p = {p_anova:.4f}")

    if p_val < 0.05:
        print("✅ Reject H₀: Sleep duration significantly affects performance.")
    else:
        print("❌ Fail to reject H₀: No significant effect found.")

if __name__ == "__main__":
    hypothesis_tests()
