
import polars as pl
from pathlib import Path

# Project dataset paths
input_file = Path("data/netflix_titles.csv")
output_file = Path("data/netflix_cleaned.csv")

# Check whether the original dataset exists
if not input_file.exists():
    print("Error: netflix_titles.csv not found!")
    print("Please place the file inside the data folder.")
    raise SystemExit

# Load Netflix dataset
print("Loading Netflix dataset...")
df = pl.read_csv(
    input_file,
    infer_schema_length=10000,
    try_parse_dates=False
)

print("Original dataset shape:", df.shape)

# Remove duplicate rows
df = df.unique()

# Clean text columns
text_columns = [
    "type",
    "title",
    "director",
    "cast",
    "country",
    "rating",
    "duration",
    "listed_in",
    "description"
]

for column in text_columns:
    if column in df.columns:
        df = df.with_columns(
            pl.col(column)
            .cast(pl.String)
            .str.strip_chars()
            .replace("", None)
        )

# Fill missing values
columns_to_fill = [
    "director",
    "cast",
    "country",
    "rating",
    "duration"
]

for column in columns_to_fill:
    if column in df.columns:
        df = df.with_columns(
            pl.col(column).fill_null("Unknown")
        )

# Convert date_added column to date format
if "date_added" in df.columns:
    df = df.with_columns(
        pl.col("date_added")
        .str.strptime(
            pl.Date,
            format="%B %d, %Y",
            strict=False
        )
    )

# Save cleaned dataset
df.write_csv(output_file)

print("\nData cleaning completed successfully!")
print("Cleaned dataset shape:", df.shape)
print("Cleaned file saved at:", output_file)
