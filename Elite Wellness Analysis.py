import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_squared_error, r2_score

# Load the dataset
df = pd.read_excel("Raw Gym Membership Dataset.xlsx")

# Clean Headers
df.columns = [c.strip().lower() for c in df.columns]

# Fix the specific typo in your dataset: 'abonoment_type' - 'subscription_type'
df = df.rename(columns={'abonoment_type': 'subscription_type'})

print("Corrected Columns Names:", df.columns.tolist())

# HANDLE MISSING DATA & TYPES
# Fill age with median
df['age'] = pd.to_numeric(df['age'], errors='coerce')
df['age'] = df['age'].fillna(df['age'].median())

# Fill visits with 0
df['visit_per_week'] = pd.to_numeric(df['visit_per_week'], errors='coerce').fillna(0)

# Convert Personal Training to 1 and 0 (Numeric for the model)
df['pt_binary'] = df['personal_training'].map({True: 1, False: 0, 'True': 1, 'False': 0}).fillna(0)

# Drop duplicates
df = df.drop_duplicates()

# Final inspection of cleaned data
print("\n Cleaned Data Info:")
print(df.info())
print(df.head())

# Save cleaned data to a CSV file for reference
df.to_csv("cleaned_gym_data.csv", index=False)

# Reload the data from the CSV file
df = pd.read_csv ("cleaned_gym_data.csv")

# EDA: Visualization #

plt.figure(figsize=(10,6))
sns.boxplot(
    data=df,
    x='subscription_type',
    y='visit_per_week',
    hue='subscription_type', # Link the colour to the x-axis variable
    palette='Set2',
    legend=False             # Remove the redundant legend
)
plt.title('Weekly Gym usage by Subscription Tier')
plt.savefig('usage_by_tier.png')
plt.show()

# EDA: Age vs Engagement #
plt.figure(figsize=(10,6))
sns.scatterplot(data=df, x='age', y='visit_per_week', hue='subscription_type', alpha=0.6)
plt.title('Engagement Vs Age')
plt.savefig('age_engagement.png')
plt.show()

# CRISP-DM Regression Analysis

# CRISP-DM: Modeling
# We use Age, Time in Gym, and PT status to predict Weekly Visits
X = df[['age', 'avg_time_in_gym', 'pt_binary']]
y = df['visit_per_week']

# Split Data ( 80% Training 20% Testing)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2,
                                                    random_state=12334)

# Train Regression
model = LinearRegression()
model.fit(X_train, y_train)

# Output Results
predictions = model.predict(X_test)
print(f"Model Accuracy (R2 Score): {r2_score(y_test, predictions):.4f}")

# Example Prediction
# Predict Visits for a 30-y/o, spending 60 mins in gym, with no Personal Trainer
sample_data = pd.DataFrame([[30, 60, 0]], columns=['age','avg_time_in_gym','pt_binary'])
prediction = model.predict(sample_data)
print(f"Predicted Visits per week for the profile: {model.predict(sample_data)[0]:.1f}")





