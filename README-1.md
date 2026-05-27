# Delivery Dataset - Data Cleaning

Dataset of 75 delivery orders collected from Jan to Mar 2024.

## Files

- `raw_data.csv` - original dataset with quality issues
- `data_cleaning.py` - cleaning script
- `cleaned_data.csv` - cleaned output
- `data_dictionary.md` - column descriptions

## Issues found in raw data

- Mixed date formats in order_date
- Lowercase/uppercase inconsistency in city names
- Missing values in delivery_time_mins and rating
- 2 duplicate order IDs
- Outliers in delivery_time_mins (values above 300 mins)

## How to run

```bash
pip install pandas
python data_cleaning.py
```

Cleaned file gets saved as cleaned_data.csv in the same folder.
