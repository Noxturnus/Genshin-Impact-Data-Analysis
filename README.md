# Genshin Impact Data Analysis

## Project Overview

This project is a Python-based data analysis project developed for CIS 3120 - Programming Analytics with Python at Baruch College.

The project analyzes Genshin Impact character data, focusing on level 90 base statistics, character rarity, element and weapon combinations, and ascension bonuses.

The goal is to identify character design patterns and provide insights that could support game developers in evaluating character variety and balance.

## Technologies Used

- Python
- Pandas
- Matplotlib
- Object-Oriented Programming (OOP)
- Regular Expressions (Regex)
- Exploratory Data Analysis (EDA)
- Data Cleaning and Visualization

## Data Cleaning

- Selected relevant columns from the original dataset.
- Identified and removed duplicate records.
- Replaced missing values with "Unknown".
- Converted release dates into a standardized datetime format.
- Exported the cleaned dataset to a new CSV file.

## Business Questions

1. How do the average base stats of 4-star and 5-star characters differ?
2. Which element and weapon combinations are the most and least common?
3. Which ascension bonuses are the most common, and how do bonus values compare within the same stat type?

## Key Findings

- The average HP of 5-star characters is 12.52% higher than that of 4-star characters.
- The average ATK of 5-star characters is 24.59% higher.
- The average DEF of 5-star characters is 4.55% higher.
- Hydro and Sword is the most common element and weapon combination in the dataset.
- Hydro and Claymore is not represented in the dataset.
- ATK is the most common ascension bonus.

These findings are based on the dataset used in this project and do not necessarily represent the current character roster.

## Data Visualizations

### Character Rarity Comparison

![Rarity Comparison](output/rarity_comparison.png)

### Element and Weapon Distribution

![Element and Weapon Distribution](output/element_weapon_distribution.png)

### Ascension Bonus Distribution

![Ascension Bonus Distribution](output/ascension_distribution.png)

## Project Structure

| File or Folder | Description |
|---|---|
| genshin.py | Main Python analysis program |
| genshin.csv | Original character dataset |
| output/ | Cleaned data, charts, and analysis results |
| Genshin_Impact_Final_Report.pdf | Final project report |
| Genshin-data_analysis.zip | Complete project archive |
| requirements.txt | Required Python libraries |
| README.md | Project documentation |

## ZIP Archive

The `Genshin-data_analysis.zip` file contains the same project files that are available individually in this repository.

Users can either download the individual files or download the ZIP archive to access the project in a single package.

## How to Run

1. Download or clone this repository.
2. Make sure Python is installed.
3. Open a terminal in the project directory.
4. Install the required libraries:

```bash
pip install -r requirements.txt
```

5. Run the Python program:

```bash
python genshin.py
```

6. View the generated results in the `output` folder.

## Business Applications

Game developers could use this analysis to identify underrepresented character combinations, compare character statistics, and evaluate ascension bonus design patterns.

However, additional player preference, usage, and sales data would be needed to support stronger business decisions.

## Project Information

- **Author:** Hao Pan
- **Institution:** Baruch College, CUNY
- **Course:** CIS 3120 - Programming Analytics with Python
- **Semester:** Fall 2026
- **Project Type:** Individual Academic Project
- **Status:** Completed

## Disclaimer

This project was created for educational and data analysis purposes. Genshin Impact and its related intellectual property belong to HoYoverse and their respective owners.

