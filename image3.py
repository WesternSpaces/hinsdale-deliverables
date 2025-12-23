import matplotlib.pyplot as plt

# Data - Household Income Distribution by AMI
categories = ['<60% AMI', '60-80% AMI', '80-100% AMI', '100-120% AMI', '120-140% AMI', '>140% AMI']
percentages = [36, 18, 7, 5, 3, 31]
households = [137, 68, 27, 19, 11, 118]

# Colors - gradient
colors = ['#1a365d', '#2c5282', '#3182ce', '#4299e1', '#63b3ed', '#90cdf4']

fig, ax = plt.subplots(figsize=(9, 5))

# Create horizontal bar chart
bars = ax.barh(categories, percentages, color=colors, height=0.6)

# Add percentage and household labels
for bar, pct, hh in zip(bars, percentages, households):
    width = bar.get_width()
    ax.text(width + 1, bar.get_y() + bar.get_height()/2, f'{pct}%  ({hh} households)', 
            va='center', ha='left', fontsize=10, fontweight='bold', color='#1a365d')

# Styling
ax.set_xlim(0, 50)
ax.set_xlabel('Percentage of Households', fontsize=11)
ax.set_title('Hinsdale County Household Income Distribution\n380 Year-Round Households by AMI Band', 
             fontsize=13, fontweight='bold', color='#1a365d')
ax.invert_yaxis()
ax.grid(True, axis='x', linestyle='--', alpha=0.3)
ax.set_facecolor('#fafafa')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

# Add note
ax.annotate('54% of households earn below 80% AMI',
            xy=(0.5, -0.18), xycoords='axes fraction',
            ha='center', fontsize=10, fontstyle='italic', color='#2c5282')

plt.tight_layout()
plt.subplots_adjust(bottom=0.18)
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/image3.svg', format='svg', bbox_inches='tight')
print("image3 saved!")
