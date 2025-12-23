import matplotlib.pyplot as plt
import numpy as np

# Data organized by sector
occupations = [
    # Service & Tourism
    ('Hospitality/Food Service', 'Service & Tourism', 60, 80, 100, 140),
    # Education
    ('Educational Assistant/Sub', 'Education', 30, 50, 50, 80),
    ('Teacher', 'Education', 70, 120, 120, 210),
    # Healthcare
    ('Medical Assistant/Reception', 'Healthcare', 30, 70, 50, 110),
    ('Nursing', 'Healthcare', 60, 110, 100, 200),
    ('Physician Assistant', 'Healthcare', 170, 170, 290, 290),
    # Local Government
    ('Administrative Assistant', 'Local Government', 30, 60, 50, 100),
    ('Deputy Sheriff', 'Local Government', 50, 100, 80, 170),
    ('Deputy Clerk/County Staff', 'Local Government', 80, 110, 140, 190),
    ('Sheriff/County Administrator', 'Local Government', 140, 170, 240, 290),
]

# Colors by sector
sector_colors = {
    'Service & Tourism': '#d69e2e',
    'Education': '#2f855a',
    'Healthcare': '#c53030',
    'Local Government': '#1a365d',
}

fig, ax = plt.subplots(figsize=(10, 7))

y_positions = []
y_labels = []
current_y = 0
last_sector = None

for i, (occ, sector, single_low, single_high, dual_low, dual_high) in enumerate(occupations):
    # Add spacing between sectors
    if last_sector and sector != last_sector:
        current_y += 0.5

    y_positions.append(current_y)
    y_labels.append(occ)

    color = sector_colors[sector]

    # Single worker range (solid bar)
    ax.barh(current_y, single_high - single_low, left=single_low, height=0.35,
            color=color, alpha=0.9, label=sector if sector != last_sector else '')

    # Two-worker range (lighter, offset)
    ax.barh(current_y - 0.35, dual_high - dual_low, left=dual_low, height=0.25,
            color=color, alpha=0.4)

    last_sector = sector
    current_y += 1

# Reference lines for Prop 123 thresholds
ax.axvline(x=60, color='#3182ce', linestyle='--', linewidth=2, alpha=0.8)
ax.axvline(x=100, color='#3182ce', linestyle='--', linewidth=2, alpha=0.8)

# Shade the affordable zones
ax.axvspan(0, 60, alpha=0.08, color='#3182ce')
ax.axvspan(60, 100, alpha=0.05, color='#3182ce')

# Labels for thresholds
ax.text(60, current_y + 0.3, '60% AMI\n(Rental)', ha='center', va='bottom',
        fontsize=9, color='#3182ce', fontweight='bold')
ax.text(100, current_y + 0.3, '100% AMI\n(Ownership)', ha='center', va='bottom',
        fontsize=9, color='#3182ce', fontweight='bold')

# Styling
ax.set_yticks(y_positions)
ax.set_yticklabels(y_labels)
ax.set_xlabel('Area Median Income (AMI) %', fontsize=11)
ax.set_title('Workforce Wages vs. Housing Affordability Thresholds',
             fontsize=14, fontweight='bold', color='#1a365d')
ax.set_xlim(0, 220)
ax.invert_yaxis()
ax.grid(True, axis='x', linestyle='--', alpha=0.3)
ax.set_facecolor('#fafafa')

# Remove top and right spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

# Legend for sectors
from matplotlib.patches import Patch
legend_elements = [Patch(facecolor=color, label=sector)
                   for sector, color in sector_colors.items()]
legend_elements.append(Patch(facecolor='gray', alpha=0.9, label='Single Worker'))
legend_elements.append(Patch(facecolor='gray', alpha=0.4, label='Two-Worker Household'))

ax.legend(handles=legend_elements, loc='lower right', fontsize=9, framealpha=0.9)

plt.tight_layout()
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/occupation-ami.svg', format='svg', bbox_inches='tight')
print("Chart saved!")
