from src.data_generation import generate_sleep_data
from src.visualization import visualize_data
from src.hypothesis_testing import hypothesis_tests

if __name__ == "__main__":
    print("🚀 Sleep Study Project: Start\n")

    # 1. Generate data
    generate_sleep_data()

    # 2. Visualize data
    visualize_data()

    # 3. Run hypothesis tests
    hypothesis_tests()

    print("\n✅ Project Completed Successfully.")
