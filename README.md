
# Netflix Data Preparation

## Project Description
This project focuses on preparing and cleaning the Netflix dataset using Python and Polars. It involves handling missing values, removing duplicate records, correcting data types, and organizing the dataset for accurate data analysis.

## Objectives
- Load the Netflix dataset using Polars
- Handle missing values
- Remove duplicate records
- Correct data types
- Prepare clean data for analysis

## Technologies Used
- Python
- Polars
- VS Code

## Project Structure
```text
NetflixDataPreparation/
│
├── data/
│   └── netflix_titles.csv
│
├── data_cleaning.py
├── requirements.txt
└── README.md
```

## Dataset
The Netflix dataset contains information about movies and TV shows, including:

- Show ID
- Title
- Director
- Cast
- Country
- Release Year
- Rating
- Duration
- Genre

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

## How to Run

1. Download the Netflix dataset.
2. Place `netflix_titles.csv` inside the `data` folder.
3. Open the project in VS Code.
4. Run the following command:

```bash
python data_cleaning.py
```

## Data Cleaning Process
- Load the CSV file using Polars
- Identify and handle missing values
- Remove duplicate records
- Convert columns into appropriate data types
- Save the cleaned dataset

## Expected Output
The cleaned Netflix dataset will be saved as a CSV file for further analysis.

## Conclusion
This project demonstrates data preparation and cleaning techniques using Polars. The cleaned dataset can be used for further data analysis and visualization.

## Author
Asadhi Nandini
