import matplotlib.pyplot as plt

# Data
categories = ['Couples without\nchildren', 'Couples with\nchildren', 'Adults living\nalone', 'Other\nconfigurations']
percentages = [52, 18, 14, 16]

# Colors matching the report theme
colors = ['#1a365d', '#2c5282', '#4a5568', '#718096']

fig, ax = plt.subplots(figsize=(8, 5))

# Create horizontal bar chart
bars = ax.barh(categories, percentages, color=colors, height=0.6)

# Add percentage labels on bars
for bar, pct in zip(bars, percentages):
    width = bar.get_width()
    ax.text(width + 1.5, bar.get_y() + bar.get_height()/2, f'{pct}%', 
            va='center', ha='left', fontsize=12, fontweight='bold', color='#1a365d')

# Styling
ax.set_xlim(0, 65)
ax.set_xlabel('Percentage of Households', fontsize=11)
ax.set_title('Household Composition in Hinsdale County', fontsize=14, fontweight='bold', color='#1a365d')
ax.invert_yaxis()  # Largest at top
ax.grid(True, axis='x', linestyle='--', alpha=0.3)
ax.set_facecolor('#fafafa')

# Remove top and right spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/household-composition.svg', format='svg', bbox_inches='tight')
print("Chart saved!")
