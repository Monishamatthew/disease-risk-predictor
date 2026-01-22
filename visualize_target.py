import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv('data/diabetes.csv')

# Set style
plt.style.use('default')
sns.set_palette("husl")

# Create figure
plt.figure(figsize=(10, 6))

# Create bar chart
ax = sns.countplot(x='Outcome', data=df)

# Customize the plot
plt.title('Diabetes Outcome Distribution', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Diabetes Status', fontsize=12, labelpad=10)
plt.ylabel('Count', fontsize=12, labelpad=10)

# Customize x-axis labels
ax.set_xticklabels(['No Diabetes (0)', 'Diabetes (1)'])

# Add count labels on bars
for p in ax.patches:
    ax.annotate(f'{p.get_height()}', 
                (p.get_x() + p.get_width() / 2., p.get_height()), 
                ha = 'center', va = 'center', 
                xytext = (0, 5), 
                textcoords = 'offset points',
                fontsize=12, fontweight='bold')

# Add percentage labels
total = len(df)
for i, p in enumerate(ax.patches):
    percentage = f'{(p.get_height()/total)*100:.1f}%'
    ax.annotate(percentage, 
                (p.get_x() + p.get_width() / 2., p.get_height() / 2), 
                ha = 'center', va = 'center', 
                xytext = (0, 0), 
                textcoords = 'offset points',
                fontsize=11, color='white', fontweight='bold')

# Add grid
plt.grid(axis='y', alpha=0.3)

# Adjust layout
plt.tight_layout()

# Show plot
plt.show()

# Print statistics
print("Target Distribution Statistics:")
print("=" * 40)
print(f"Total samples: {total}")
print(f"No Diabetes (0): {df['Outcome'].value_counts()[0]} ({(df['Outcome'].value_counts()[0]/total)*100:.1f}%)")
print(f"Diabetes (1): {df['Outcome'].value_counts()[1]} ({(df['Outcome'].value_counts()[1]/total)*100:.1f}%)")
print(f"Class imbalance ratio: {df['Outcome'].value_counts()[0]/df['Outcome'].value_counts()[1]:.2f}:1")
