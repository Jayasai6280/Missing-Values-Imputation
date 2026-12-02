
# Missing Values Imputation

## Project Description
This project focuses on identifying and handling missing values in a dirty dataset using Python and Pandas.

## Objective
- Examine datasets containing missing values.
- Identify missing values in each column.
- Calculate standard deviation.
- Apply Forward Fill and Backward Fill techniques.
- Save the cleaned datasets as CSV files.

## Technologies Used
- Python
- Pandas
- VS Code

## Dataset
The dataset contains:
- Date
- Temperature
- Humidity
- Sales

## Methods Used

### 1. Missing Value Detection
Used `isnull().sum()` to identify missing values in each column.

### 2. Standard Deviation
Used `std()` to calculate the standard deviation of numerical columns.

### 3. Forward Fill
Used `ffill()` to replace missing values with the previous available value.

### 4. Backward Fill
Used `bfill()` to replace missing values with the next available value.

## Output Files
- `dirty_data.csv`
- `forward_filled_data.csv`
- `backward_filled_data.csv`

## How to Run
Install Pandas:

```bash
python -m pip install pandas
```

Run the program:

```bash
python missing_values.py
```

## Result
Successfully identified missing values, calculated standard deviation, and generated cleaned datasets using Forward Fill and Backward Fill.

