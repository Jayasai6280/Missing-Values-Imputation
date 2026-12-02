import pandas as pd

# Step 1: Load dataset
df = pd.read_csv("dirty_data.csv")

print("Original Dataset:")
print(df)

# Step 2: Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Step 3: Calculate standard deviation
print("\nStandard Deviation:")
print(df.std(numeric_only=True))

# Step 4: Apply Forward Fill
forward_filled = df.ffill()

print("\nDataset After Forward Fill:")
print(forward_filled)

# Step 5: Apply Backward Fill
backward_filled = df.bfill()

print("\nDataset After Backward Fill:")
print(backward_filled)

# Step 6: Save cleaned datasets
forward_filled.to_csv("forward_filled_data.csv", index=False)
backward_filled.to_csv("backward_filled_data.csv", index=False)

print("\nBoth cleaned datasets saved successfully!")