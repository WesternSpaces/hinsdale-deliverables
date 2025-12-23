import matplotlib.pyplot as plt
import numpy as np

# Data - Household Size Distribution (Target Population)
sizes = ['1-person', '2-person', '3-person', '4-person', '5-person']
households = [10, 32, 9, 6, 1]
percentages = [17, 55, 16, 10, 2]
housing_need = ['1-BR', '1-2 BR', '2-BR', '2-BR', '3-BR']

# Colors - gradient from light to dark blue
colors = ['#4299e1', '#3182ce', '#2c5282', '#2b6cb0', '#1a365d']

fig, ax = plt.subplots(figsize=(10, 5))

# Create horizontal bars
bars = ax.barh(sizes, households, color=colors, height=0.6, alpha=0.85)

# Add labels with household count, percentage, and housing need
for bar, hh, pct, need in zip(bars, households, percentages, housing_need):
    width = bar.get_width()
    ax.text(width + 0.5, bar.get_y() + bar.get_height()/2,
            f'{hh} HH ({pct}%) → {need}',
            va='center', ha='left', fontsize=11, fontweight='bold', color='#1a365d')

# Styling
ax.set_xlim(0, 45)
ax.set_xlabel('Number of Households', fontsize=11)
ax.set_title('Target Population by Household Size\n72% are 1-2 person households, driving demand for smaller units',
             fontsize=13, fontweight='bold', color='#1a365d')
ax.invert_yaxis()
ax.grid(True, axis='x', linestyle='--', alpha=0.3)
ax.set_facecolor('#fafafa')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

# Add annotation for key insight
ax.annotate('72% of target\npopulation', xy=(32, 1.5), xytext=(38, 1.5),
            fontsize=10, fontweight='bold', color='#2c5282',
            ha='center', va='center',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#e2e8f0', edgecolor='#2c5282'))

plt.tight_layout()
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/household-size.svg', format='svg', bbox_inches='tight')
print("household-size.svg saved!")
