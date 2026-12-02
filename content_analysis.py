
import polars as pl
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# -----------------------------------
# Netflix Content Type Analysis
# -----------------------------------

# Dataset path
input_file = Path("data/netflix_cleaned.csv")

# Output folder
output_folder = Path("outputs")
output_folder.mkdir(exist_ok=True)

# Check dataset
if not input_file.exists():
    print("Error: netflix_cleaned.csv not found!")
    print("Please run clean_data.py first.")
    raise SystemExit

# Step 1: Load cleaned dataset
print("Loading Netflix dataset...")

df = pl.read_csv(input_file)

print("Dataset loaded successfully!")
print("Total records:", df.height)

# Step 2: Calculate Movies and TV Shows
content_counts = (
    df.group_by("type")
    .agg(pl.len().alias("count"))
    .sort("count", descending=True)
)

print("\nContent Type Analysis:")
print(content_counts)

# Convert data for visualization
types = content_counts["type"].to_list()
counts = content_counts["count"].to_list()

total_titles = sum(counts)

# Step 3: Calculate percentages
percentages = [
    (count / total_titles) * 100
    for count in counts
]

print("\nContent Distribution:")

for content_type, count, percentage in zip(
    types, counts, percentages
):
    print(
        f"{content_type}: {count} titles "
        f"({percentage:.2f}%)"
    )

# Step 4: Create visualizations
sns.set_theme(style="whitegrid")

# Bar chart
plt.figure(figsize=(8, 5))

sns.barplot(
    x=types,
    y=counts
)

plt.title("Netflix Movies and TV Shows")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")

for index, count in enumerate(counts):
    plt.text(
        index,
        count,
        str(count),
        ha="center",
        va="bottom"
    )

plt.tight_layout()

bar_chart_path = (
    output_folder / "content_type_bar_chart.png"
)

plt.savefig(bar_chart_path, dpi=300)
plt.close()

# Pie chart
plt.figure(figsize=(8, 6))

plt.pie(
    counts,
    labels=types,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Netflix Content Type Distribution")
plt.tight_layout()

pie_chart_path = (
    output_folder / "content_type_pie_chart.png"
)

plt.savefig(pie_chart_path, dpi=300)
plt.close()

# Step 5: Generate summary report
summary_path = output_folder / "content_summary.txt"

with open(summary_path, "w", encoding="utf-8") as file:
    file.write("NETFLIX CONTENT TYPE ANALYSIS\n")
    file.write("============================\n\n")

    file.write(f"Total Netflix Titles: {total_titles}\n\n")

    for content_type, count, percentage in zip(
        types, counts, percentages
    ):
        file.write(
            f"{content_type}: {count} "
            f"({percentage:.2f}%)\n"
        )

    file.write("\nKEY FINDINGS\n")
    file.write("------------\n")

    if len(counts) >= 2:
        if counts[0] > counts[1]:
            file.write(
                f"{types[0]} are more common than {types[1]}.\n"
            )
        elif counts[0] < counts[1]:
            file.write(
                f"{types[1]} are more common than {types[0]}.\n"
            )
        else:
            file.write(
                "Movies and TV Shows have equal counts.\n"
            )

print("\nAnalysis completed successfully!")
print("Bar chart saved:", bar_chart_path)
print("Pie chart saved:", pie_chart_path)
print("Summary report saved:", summary_path)
