import matplotlib.pyplot as plt
import numpy as np

# Data - Change from 2025 to 2026
categories = [
    'Health Care',
    'Housing',
    'Food',
    'Child Care',
    'Transportation',
    'Broadband/Cell',
    'Other Necessities',
    'Taxes (net)'
]

# 2026 - 2025 values
changes = [
    1504 - 884,    # Health Care: +620
    800 - 1100,    # Housing: -300
    760 - 960,     # Food: -200
    497 - 617,     # Child Care: -120
    826 - 826,     # Transportation: 0
    139 - 139,     # Broadband: 0
    439 - 439,     # Other: 0
    737 - 737      # Taxes: 0
]

# Filter to show only non-zero changes for cleaner chart
categories_filtered = [c for c, v in zip(categories, changes) if v != 0]
changes_filtered = [v for v in changes if v != 0]

# Colors - red for increases, blue for decreases
colors = ['#c53030' if v > 0 else '#2b6cb0' for v in changes_filtered]

fig, ax = plt.subplots(figsize=(8, 4))

# Create horizontal bar chart
bars = ax.barh(categories_filtered, changes_filtered, color=colors, height=0.6)

# Add value labels
for bar, val in zip(bars, changes_filtered):
    width = bar.get_width()
    label = f'+${val:,}' if val > 0 else f'-${abs(val):,}'
    ha = 'left' if val > 0 else 'right'
    offset = 15 if val > 0 else -15
    ax.text(width + offset, bar.get_y() + bar.get_height()/2,
            label, va='center', ha=ha, fontsize=11, fontweight='bold',
            color='#333')

# Styling
ax.axvline(x=0, color='#333', linewidth=1)
ax.set_xlabel('Monthly Change ($)', fontsize=11)
ax.set_title('Self-Sufficiency Budget Shift: 2025 → 2026\n3-Person Household (2 adults + 1 child)',
             fontsize=12, fontweight='bold', color='#1a365d')
ax.set_xlim(-400, 750)
ax.invert_yaxis()
ax.grid(True, axis='x', linestyle='--', alpha=0.3)
ax.set_facecolor('#fafafa')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(False)

# Add annotation
ax.annotate('Families cut housing, food & child care\nto cover rising health care costs',
            xy=(0.98, 0.02), xycoords='axes fraction',
            ha='right', va='bottom', fontsize=9, fontstyle='italic',
            color='#4a5568',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#e2e8f0', edgecolor='none'))

plt.tight_layout()
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/budget-shift.svg', format='svg', bbox_inches='tight')
print("budget-shift.svg saved!")
