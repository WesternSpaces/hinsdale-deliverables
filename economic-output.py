import matplotlib.pyplot as plt
import numpy as np

# Data - Hinsdale County 2023 Value of Goods and Services
sectors = [
    'Services - Other',
    'Services - Financial',
    'Governmental enterprises',
    'Mining and Minerals',
    'Household Spending',
    'Construction - Nonresidential',
    'Services - Property Related',
    'Wholesale and Retail',
    'Restaurant/Drinking',
    'Manufacturing - Alcoholic Bev.',
    'Manufacturing - Industrial',
    'Education',
    'Transportation',
    'Utilities',
    'Health Care',
    'Agriculture',
    'Construction - Residential',
    'Manufacturing - Specialized'
]

values = [
    14121840,
    9062130,
    8561250,
    7555368,
    7410917,
    4274629,
    3260629,
    2929590,
    2851971,
    2209427,
    1837032,
    1708270,
    1375592,
    981787,
    797942,
    667467,
    607062,
    363767
]

# Convert to millions
values_millions = [v / 1_000_000 for v in values]

# Colors - gradient from dark to light blue
primary_blue = '#1a365d'
colors = plt.cm.Blues(np.linspace(0.3, 0.9, len(sectors)))[::-1]

fig, ax = plt.subplots(figsize=(10, 8))

# Create horizontal bar chart
bars = ax.barh(sectors, values_millions, color=colors, height=0.7)

# Add value labels
for bar, val in zip(bars, values_millions):
    width = bar.get_width()
    ax.text(width + 0.2, bar.get_y() + bar.get_height()/2,
            f'${val:.1f}M', va='center', ha='left', fontsize=9, color='#333')

# Styling
ax.set_xlabel('Value (Millions $)', fontsize=11)
ax.set_title('Hinsdale County Economic Output by Sector\nLocal Economy: $70.6M (2023)',
             fontsize=13, fontweight='bold', color=primary_blue)
ax.set_xlim(0, 17)
ax.invert_yaxis()
ax.grid(True, axis='x', linestyle='--', alpha=0.3)
ax.set_facecolor('#fafafa')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

# Add annotation for tourism/vacation spending
ax.annotate('+ Tourism & Vacation Homes: $21.8M\nTotal County Output: $92.4M',
            xy=(0.98, 0.02), xycoords='axes fraction',
            ha='right', va='bottom', fontsize=10, fontstyle='italic',
            color='#2c5282',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#e2e8f0', edgecolor='none'))

plt.tight_layout()
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/economic-output.svg', format='svg', bbox_inches='tight')
print("economic-output.svg saved!")
