from collections import Counter
import statistics
from typing import List, Dict, Tuple


class ColorStatistics:
    def __init__(self, colors: List[str]):
        self.colors = colors
        self.frequency_map = Counter(colors)

    # QUESTION ONE
    def get_mean_color(self) -> str:
        # mean is kinda vague in the categorical data like this, mode fits more
        return self.frequency_map.most_common(1)[0][0]

    # QUESTION TWO
    def get_most_worn_color(self) -> Tuple[str, int]:
        # return the most common color with fdrequency
        most_common = self.frequency_map.most_common(1)[0]
        return most_common[0], most_common[1]

    # QUESTION THREE
    def get_median_color(self) -> str:
        sorted_colors = sorted(self.colors)
        n = len(sorted_colors)

        if n % 2 == 0:
            return sorted_colors[n // 2 - 1]
        else:
            return sorted_colors[n // 2]

    # QUESTION FOUR - Bonus
    def calculate_variance(self) -> float:
        frequencies = list(self.frequency_map.values())
        return statistics.variance(frequencies)

    # QUESTION FIVE - Bonus
    def probability_of_color(self, color: str) -> float:
        total_count = len(self.colors)
        color_count = self.frequency_map.get(color.upper(), 0)
        return color_count / total_count if total_count > 0 else 0.0

    def get_frequency_dict(self) -> Dict[str, int]:
        return dict(self.frequency_map)