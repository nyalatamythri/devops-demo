import pandas as pd

# 1. Create a DataFrame from a dictionary
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Age': [25, 30, 22, 35, 28],
    'City': ['New York', 'London', 'Paris', 'Tokyo', 'Sydney']
}
df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)
print("\n")

# 2. Sample 2 random rows from the DataFrame
# The 'n' parameter specifies the number of rows to sample.
sampled_rows = df.sample(n=2)

print("Sampled Rows (n=2):")
print(sampled_rows)
print("\n")

# 3. Sample a fraction of the DataFrame (e.g., 50%)
# The 'frac' parameter specifies the fraction (between 0 and 1).
sampled_fraction = df.sample(frac=0.5)

print("Sampled Fraction (frac=0.5):")
print(sampled_fraction)
print("\n")

# 4. Sample with replacement
# The 'replace=True' parameter allows the same row to be selected multiple times.
sampled_with_replacement = df.sample(n=3, replace=True, random_state=42) # random_state for reproducibility

print("Sampled with Replacement (n=3, random_state=42):")
print(sampled_with_replacement)
