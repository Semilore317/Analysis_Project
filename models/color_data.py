from dataclasses import dataclass
from typing import Dict


@dataclass
class ColorFrequency:
    color: str
    frequency: int

    def __repr__(self):
        return f"ColorFrequency(color='{self.color}', frequency={self.frequency})"


@dataclass
class AnalysisResult:
    mean_color: str
    most_worn_color: str
    most_worn_count: int
    median_color: str
    variance: float
    red_probability: float
    frequency_distribution: Dict[str, int]

    def __str__(self):
        return f"""
                Analysis Results:
                -----------------
                Mean Color: {self.mean_color}
                Most Worn: {self.most_worn_color} ({self.most_worn_count} times)
                Median Color: {self.median_color}
                Variance: {self.variance:.2f}
                Probability of RED: {self.red_probability:.4f}
        """