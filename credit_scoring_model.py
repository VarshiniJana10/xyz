# import pandas as pd
# #load the dataset
# filename = "loan_data.csv"  
# df = pd.read_csv(filename)
# # df=pd.read_csv("D:\ML\loan_data.csv")

# df.head(10)

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# %matplotlib inline  # This must be its own line without comments

# Load dataset
df = pd.read_csv(r"D:\ML\loan_data.csv")

# Fill missing values
df.fillna({'income': df['income'].median()}, inplace=True)
df.fillna({'loan_amount': df['loan_amount'].median()}, inplace=True)
df.fillna({'credit_history': df['credit_history'].mode()[0]}, inplace=True)

# Set seaborn style
sns.set(style='whitegrid')

# Create plots
fig, axes = plt.subplots(1, 2, figsize=(14, 4))

sns.histplot(df['income'], kde=True, bins=30, ax=axes[0])
axes[0].set_title("Income Distribution")

sns.histplot(df['loan_amount'], kde=True, bins=30, ax=axes[1])
axes[1].set_title("Loan Amount Distribution")

plt.tight_layout()
plt.show()
