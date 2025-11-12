from collections import Counter
import statistics
from typing import List, Dict, Tuple


class ColorStatistics:
    """Performs statistical analysis on color data"""

    def __init__(self, colors: List[str]):
        self.colors = colors
        self.frequency_map = Counter(colors)

    def get_mean_color(self) -> str:
        """Return the mode (most frequent color)"""
        return self.frequency_map.most_common(1)[0][0]

    def get_most_worn_color(self) -> Tuple[str, int]:
        """Return most frequently worn color with count"""
        most_common = self.frequency_map.most_common(1)[0]
        return most_common[0], most_common[1]

    def get_median_color(self) -> str:
        """Return median color"""
        sorted_colors = sorted(self.colors)
        n = len(sorted_colors)

        if n % 2 == 0:
            return sorted_colors[n // 2 - 1]
        else:
            return sorted_colors[n // 2]

    def calculate_variance(self) -> float:
        """Calculate variance of color frequencies"""
        frequencies = list(self.frequency_map.values())
        return statistics.variance(frequencies)

    def probability_of_color(self, color: str) -> float:
        """Calculate probability of specific color"""
        total_count = len(self.colors)
        color_count = self.frequency_map.get(color.upper(), 0)
        return color_count / total_count if total_count > 0 else 0.0

    def get_frequency_dict(self) -> Dict[str, int]:
        """Return dictionary of colors and frequencies"""
        return dict(self.frequency_map)