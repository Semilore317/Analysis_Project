from bs4 import BeautifulSoup
from typing import List
# import colornames
# import webcolors
# from colour import Color


class ColorDataExtractor:
    # handle html parsing and validate colors before extracting
    def __init__(self, html_file_path: str):
        self.html_file_path = html_file_path
        self.raw_colors = []
        self.cleaned_colors = []
        self.corrections_made = {}

    def extract_from_html(self) -> List[str]:
        # parse hyml and extract all colors
        with open(self.html_file_path, 'r') as file:
            soup = BeautifulSoup(file, 'html.parser')

        color_cells = soup.find_all('td')

        for cell in color_cells:
            text = cell.get_text().strip()
            if text and ',' in text:
                colors = [color.strip() for color in text.split(',')]
                self.raw_colors.extend(colors)

        return self.raw_colors
# can't seem to find a neat way to validate color names without unexpected edge cases
    # def clean_data(self) -> List[str]:
    #     # use colornames to correct errors if any
    #     self.cleaned_colors = []
    #     self.corrections_made = {}
    #
    #     for color in self.raw_colors:
    #         try:
    #             hex_value = webcolors.name_to_hex(color)
    #             corrected_name = webcolors.hex_to_name(hex_value)
    #
    #             if corrected_name.upper() != color.upper():
    #                 self.corrections_made[color] = corrected_name.upper()
    #
    #             self.cleaned_colors.append(corrected_name.upper())
    #
    #         except Exception as e:
    #             # if colornames can't handle it, skip it
    #             print(f" Skipping invalid color: '{color}'")
    #
    #     # report corrections
    #     if self.corrections_made:
    #         print(f"\nAuto-corrected {len(self.corrections_made)} color(s):")
    #         for original, corrected in self.corrections_made.items():
    #             print(f"    '{original}' → '{corrected}'")
    #         print()
    #
    #     return self.cleaned_colors

    def clean_data(self) -> List[str]:

        # forget color validation, just uppercase everything
        self.cleaned_colors = [color.upper() for color in self.raw_colors]
        return self.cleaned_colors

    def get_colors(self) -> List[str]:
        # main method
        self.extract_from_html()
        return self.clean_data()


