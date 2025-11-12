from analytics.color_statistics import ColorStatistics
from extractors.color_extractor import ColorDataExtractor
from other.recursive_searcher import recursive_search
from other.binary_converter import BinaryConverter
from other.fibonacci import sum_fibonacci
from database.db_manager import DatabaseManager
from config.Settings import DatabaseConfig, AppConfig


class BincomColorAnalysis:
    def __init__(self, html_file: str = None):
        self.html_file = html_file or AppConfig.HTML_FILE_PATH
        self.extractor = None
        self.statistics = None
        self.colors = []

    def run_analysis(self):
        print("BINCOM ICT COLOR ANALYSIS SYSTEM".center(70))

        print("\n[1] EXTRACTING COLOR DATA")
        print("-" * 70)
        self.extractor = ColorDataExtractor(self.html_file)
        self.colors = self.extractor.get_colors()
        print(f"    Total colors extracted: {len(self.colors)}")

        print("\n[2] STATISTICAL ANALYSIS")
        print("-" * 70)
        self.statistics = ColorStatistics(self.colors)

        mean_color = self.statistics.get_mean_color()
        print(f"    Mean Color (Mode): {mean_color}")

        most_worn, count = self.statistics.get_most_worn_color()
        print(f"    Most Worn Color: {most_worn} ({count} times)")

        median_color = self.statistics.get_median_color()
        print(f"    Median Color: {median_color}")

        variance = self.statistics.calculate_variance()
        print(f"    Variance: {variance:.2f}")

        prob_red = self.statistics.probability_of_color('RED')
        print(f"    Probability of RED: {prob_red:.4f} ({prob_red * 100:.2f}%)")

        print("\n[3] COLOR FREQUENCY DISTRIBUTION")
        print("-" * 70)
        freq_dict = self.statistics.get_frequency_dict()
        for color, freq in sorted(freq_dict.items(), key=lambda x: x[1], reverse=True):
            bar = "█" * (freq // 2)
            print(f"    {color:12s} | {bar} {freq}")

        print("\n[4] DATABASE OPERATIONS")
        print("-" * 70)
        self.save_to_database()

        print("\n[5] RECURSIVE SEARCH DEMONSTRATION")
        print("-" * 70)
        test_list = [3, 7, 1, 9, 4, 6, 2, 8, 5]
        target = 6
        result = recursive_search(test_list, target)
        print(f"    Array: {test_list}")
        print(f"    Target: {target}")
        print(f"    Result: Found at index {result}")

        print("\n[6] BINARY TO DECIMAL CONVERSION")
        print("-" * 70)
        converter = BinaryConverter(4)
        binary, decimal = converter.generate_and_convert()
        print(f"    Random Binary: {binary}")
        print(f"    Decimal Value: {decimal}")

        print("\n[7] FIBONACCI SEQUENCE")
        print("-" * 70)
        fib_sum = sum_fibonacci(50)
        print(f"    Sum of first 50 Fibonacci numbers: {fib_sum:,}")

        print("\n" + "=" * 70)
        print("ANALYSIS COMPLETE!".center(70))
        print("=" * 70 + "\n")

    def save_to_database(self):
        db = DatabaseManager(
            dbname=DatabaseConfig.DB_NAME,
            user=DatabaseConfig.DB_USER,
            password=DatabaseConfig.DB_PASSWORD,
            host=DatabaseConfig.DB_HOST,
            port=getattr(DatabaseConfig, "DB_PORT", 5432)
        )

        try:
            db.connect()
            db.create_table()
            freq_dict = self.statistics.get_frequency_dict()
            if freq_dict:
                db.save_colors(freq_dict)
        except Exception as e:
            print(f"Database error: {e}")
        finally:
            db.close()


if __name__ == "__main__":
    app = BincomColorAnalysis()
    app.run_analysis()