Titanic Dataset Cleaning Project

This project demonstrates data cleaning and preprocessing on the Titanic dataset using Python and Pandas. 
The goal is to handle missing data, rename confusing columns, remove duplicates, and prepare the dataset for further analysis or machine learning.

Features Performed: 
Loaded dataset using pandas
Checked and handled missing values
Replaced missing Age values with the mean age
Replaced missing Cabin values with "Unknown"
Renamed Pclass → PassengerClass for clarity
Filled missing Embarked values using the mode
Checked and removed duplicates (if any)
Confirmed the correct data types of all columns
Computed correlation between selected features

Requirements:
pandas library installed

Output Example: 
Missing Age → Replaced with average
Missing Cabin → Replaced with "Unknown"
Missing Embarked → Replaced with mode
0 Duplicates Found
