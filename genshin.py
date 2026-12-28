import pandas as pd
import matplotlib.pyplot as plt
import os

# Create output folder
os.makedirs("output", exist_ok=True)

#Data Cleaning

# Load original csv
df = pd.read_csv('genshin.csv', encoding='cp1252')

# Before Data Cleaning
print("------------------------------------------------")
print("Before Data Cleaning:\n")

print("Dataset preview:\n", df.head(), "\n")
print("Data types:\n", df.dtypes, "\n")
print("Dataset shape:", df.shape, "\n")
print("Missing values:\n", df.isnull().sum(), "\n")
print("Duplicate rows:", df.duplicated().sum(), "\n")


#change data to our wanted columns
genshin_list = [
    'character_name', 
    "rarity",
    "region",
    "vision",
    "weapon_type",
    "release_date",
    "limited",
    "hp_90_90",
    "atk_90_90",
    "def_90_90",
    "ascension",
    "special_6"
]

df = df[genshin_list]

# Replace all missing values with Unknown
df = df.fillna("Unknown")

# Convert date columns to datetime
for col in df.columns:
    if "date" in col.lower():
        df[col] = pd.to_datetime(df[col], format="%m/%d/%y")


df = df.drop_duplicates()

print("------------------------------------------------")
print("After Data Cleaning:\n")

print("Dataset preview:\n", df.head(), "\n")
print("Data types:\n", df.dtypes, "\n")
print("Dataset shape:\n", df.shape, "\n")
print("Missing values:\n", df.isnull().sum().sum(), "\n")
print("Duplicate rows:\n", df.duplicated().sum(), "\n")

#save the clean data to new csv file
df.to_csv("output/genshin_cleaned.csv", index=False)

#define a class to summarize the data
class GenshinCharacter:
    def __init__(self, data):
        self.data = data

    def summary(self):
        print("Total Characters:", len(self.data))
        print("Average HP:", round(self.data["hp_90_90"].mean(), 2))
        print("Average ATK:", round(self.data["atk_90_90"].mean(), 2))
        print("Average DEF:", round(self.data["def_90_90"].mean(), 2))
        
        # Find highest base stats
        print(f"Highest HP: {self.data.loc[self.data['hp_90_90'].idxmax()]['character_name']} ({self.data['hp_90_90'].max()})")        
        print(f"Highest ATK: {self.data.loc[self.data['atk_90_90'].idxmax()]['character_name']} ({self.data['atk_90_90'].max()})")
        print(f"Highest DEF: {self.data.loc[self.data['def_90_90'].idxmax()]['character_name']} ({self.data['def_90_90'].max()})")

        # Find lowest base stats
        print(f"Lowest HP: {self.data.loc[self.data['hp_90_90'].idxmin()]['character_name']} ({self.data['hp_90_90'].min()})")
        print(f"Lowest ATK: {self.data.loc[self.data['atk_90_90'].idxmin()]['character_name']} ({self.data['atk_90_90'].min()})")
        print(f"Lowest DEF: {self.data.loc[self.data['def_90_90'].idxmin()]['character_name']} ({self.data['def_90_90'].min()})")

# Create character analyzer
genshin = GenshinCharacter(df)
print("------------------------------------------------")
print("Character Summary:\n")
genshin.summary()

#compare value of different rarity of characters
class CompareRarity(GenshinCharacter):
    def compare_rarity(self):
        rarity_counts = self.data['rarity'].value_counts()
        print("Rarity Counts:\n", rarity_counts, "\n")

        # Calculate average stats by rarity
        rarity_stats = self.data.groupby("rarity")[["hp_90_90", "atk_90_90", "def_90_90"]].mean()
        print("Average Stats by Rarity:\n", rarity_stats.round(2), "\n")

        # Calculate the percentage difference
        four_star = rarity_stats.loc[4]
        five_star = rarity_stats.loc[5]

        percentage_difference = (five_star - four_star) / four_star * 100

        print("Percentage Difference (%):\n", percentage_difference.round(2), "\n")

        # Save rarity summary
        rarity_stats.round(2).to_csv("output/rarity_summary.csv", index=True)

        return percentage_difference    
    
rarity = CompareRarity(df)

print("------------------------------------------------")
print("Rarity Comparison:\n")
percentage_difference = rarity.compare_rarity()



#count the distribution of elements and weapons
class ElementWeaponAnalysis(GenshinCharacter):
    def analyze_distribution(self):
        # Count elements and weapons
        element_counts = self.data["vision"].value_counts()
        weapon_counts = self.data["weapon_type"].value_counts()

        print("Element Distribution:\n", element_counts, "\n")
        print("Weapon Distribution:\n", weapon_counts, "\n")

        # Count element and weapon combinations
        combination_counts = pd.crosstab(self.data["vision"], self.data["weapon_type"])
        print("Element and Weapon Combinations:\n", combination_counts, "\n")

        # Save combination counts
        combination_counts.to_csv("output/element_weapon_distribution.csv", index=True)

        return combination_counts

element_weapon = ElementWeaponAnalysis(df)

print("------------------------------------------------")
print("Element and Weapon Distribution:\n")

combination_counts = element_weapon.analyze_distribution()



#analyze the distribution of ascension bonuses
class CompareAscension(GenshinCharacter):
    def compare_ascension(self):
        # Count ascension bonus types
        ascension_counts = self.data["ascension"].value_counts()
        print("Ascension Bonus Distribution:\n", ascension_counts, "\n")
        ascension_data = self.data.copy()
        values = ascension_data["special_6"].astype(str)

        # Extract numerical values using Regex
        numbers = values.str.extract(r"(\d+\.?\d*)")
        ascension_data["ascension_value"] = numbers[0].astype(float)

        # Identify bonus units
        ascension_data["unit"] = values.str.contains("%").map({True: "%", False: "Flat"})
        print("Missing Ascension Values:", ascension_data["ascension_value"].isnull().sum(), "\n")

        # Calculate bonus statistics
        ascension_stats = ascension_data.groupby(["ascension", "unit"])["ascension_value"].agg(["count", "mean", "min", "max"])
        ascension_stats["difference"] = ascension_stats["max"] - ascension_stats["min"]

        ascension_stats = ascension_stats.sort_values("count", ascending=False)
        print("Ascension Bonus Statistics:\n", ascension_stats.round(2), "\n")

        # Save ascension statistics
        ascension_stats.round(2).to_csv("output/ascension_statistics.csv", index=True)

        return ascension_counts, ascension_stats


ascension = CompareAscension(df)

print("------------------------------------------------")
print("Ascension Bonus Analysis:\n")

ascension_counts, ascension_stats = ascension.compare_ascension()





#bar chart for rarity comparison
plt.figure(figsize=(10, 6))
bars = plt.bar(["HP", "ATK", "DEF"], percentage_difference.values, color=['blue', 'orange', 'green'])
plt.bar_label(bars, fmt="%.2f%%", padding=3)
plt.title("Base Stat Difference: 5-Star vs 4-Star")
plt.xlabel("Base Stats")
plt.ylabel("Percentage Difference (%)")
plt.ylim(0, 28)
plt.savefig("output/rarity_comparison.png")
plt.close()

#heatmap for element and weapon distribution
plt.figure(figsize=(10, 6))
plt.imshow(combination_counts, cmap="Blues", aspect="auto")
plt.xticks(range(len(combination_counts.columns)), combination_counts.columns)
plt.yticks(range(len(combination_counts.index)), combination_counts.index)
plt.colorbar(label="Number of Characters")

# Add text annotations to each cell
for i in range(len(combination_counts.index)):
    for j in range(len(combination_counts.columns)):
        plt.text(j, i, combination_counts.iloc[i, j],
                 ha="center", va="center")
plt.title("Character Distribution by Element and Weapon")
plt.xlabel("Weapon Type")
plt.ylabel("Element")
plt.tight_layout()
plt.savefig("output/element_weapon_distribution.png")
plt.close()


#Horizontal Bar Chart for Ascension Bonus Distribution
plt.figure(figsize=(10, 8))
plt.barh(ascension_counts.index, ascension_counts.values)
plt.gca().invert_yaxis()

# Display the number of characters
for i in range(len(ascension_counts)):
    plt.text(ascension_counts.iloc[i] + 0.2, i,
             ascension_counts.iloc[i], va="center")
plt.title("Ascension Bonus Distribution")
plt.xlabel("Number of Characters")
plt.ylabel("Ascension Bonus")
plt.xlim(0, ascension_counts.max() * 1.15)
plt.tight_layout()
plt.savefig("output/ascension_distribution.png")
plt.close()


#Q2 need: Find the most and least common element and weapon combinations
combinations = combination_counts.stack()

most_common = combinations[combinations == combinations.max()]
least_common = combinations[combinations == combinations.min()]

#Q2 need: Find the least common existing combinations
existing_combinations = combinations[combinations > 0]
least_existing = existing_combinations[existing_combinations == existing_combinations.min()]

#Q3 need: Find the most common ascension bonuses
most_common_ascension = ascension_counts[ascension_counts == ascension_counts.max()]

#threee bussiness questions
with open("output/business_questions.txt", "w", encoding="utf-8") as file:

    file.write("Business Questions\n")
    file.write("------------------------------------------------\n")

    # Question 1
    file.write("\nQuestion 1: How do the average base stats of 4-star and 5-star characters differ?\n")

    file.write(f"\nThe average HP of 5-star characters is {percentage_difference['hp_90_90']:.2f}% higher than 4-star characters.\n")
    file.write(f"The average ATK of 5-star characters is {percentage_difference['atk_90_90']:.2f}% higher than 4-star characters.\n")
    file.write(f"The average DEF of 5-star characters is {percentage_difference['def_90_90']:.2f}% higher than 4-star characters.\n")

    # Question 2
    file.write("\nQuestion 2: Which element and weapon combinations are the most and least common?\n")

    file.write("\nThe most common element and weapon combinations are:\n")
    file.write(most_common.to_string() + "\n")

    file.write("\nThe least common element and weapon combinations are:\n")
    file.write(least_common.to_string() + "\n")

    file.write("\nThe least common existing element and weapon combinations are:\n")
    file.write(least_existing.to_string() + "\n")

    # Question 3
    file.write("\nQuestion 3: Which ascension bonuses are the most common, and how do bonus values compare within the same stat type?\n")

    file.write("\nThe most common ascension bonuses are:\n")
    file.write(most_common_ascension.to_string() + "\n")

    file.write("\nThe average, minimum, maximum and difference within each ascension bonus type are:\n")
    file.write(ascension_stats[["mean", "min", "max", "difference"]].round(2).to_string() + "\n")

print("\nBusiness questions saved to output/business_questions.txt")