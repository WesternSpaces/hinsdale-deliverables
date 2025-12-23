import matplotlib.pyplot as plt
import numpy as np

# Data - Housing Affordability Gap
ami_levels = ['60% AMI', '80% AMI', '100% AMI', '120% AMI', '140% AMI', '150% AMI']
affordable = [163, 215, 275, 335, 390, 425]  # in thousands
median_price = 563  # median home price
gaps = [median_price - a for a in affordable]

# Colors
primary_blue = '#1a365d'
gap_red = '#c53030'

fig, ax = plt.subplots(figsize=(10, 6))

y_pos = np.arange(len(ami_levels))
bar_height = 0.5

# Plot affordable amounts (blue)
bars1 = ax.barh(y_pos, affordable, height=bar_height, color=primary_blue, alpha=0.8, label='Affordable')

# Plot gaps (red) stacked after affordable
bars2 = ax.barh(y_pos, gaps, height=bar_height, left=affordable, color=gap_red, alpha=0.3, label='Gap to Median')

# Add vertical line for median price
ax.axvline(x=median_price, color=gap_red, linestyle='--', linewidth=2, label=f'Median Price (${median_price}k)')

# Add labels on bars
for i, (aff, gap) in enumerate(zip(affordable, gaps)):
    ax.text(aff/2, i, f'${aff}k', ha='center', va='center', fontsize=9, fontweight='bold', color='white')
    # Position gap label based on gap size - shift left if small to avoid legend
    if gap < 150:
        ax.text(aff + gap/2 - 30, i, f'Gap: ${gap}k', ha='center', va='center', fontsize=8, color=gap_red, fontweight='bold')
    else:
        ax.text(aff + gap/2, i, f'Gap: ${gap}k', ha='center', va='center', fontsize=8, color=gap_red, fontweight='bold')

# Styling
ax.set_yticks(y_pos)
ax.set_yticklabels(ami_levels)
ax.set_xlabel('Home Price ($thousands)', fontsize=11)
ax.set_title('Housing Affordability Gap in Hinsdale County\nMaximum Affordable Purchase Price vs. Median Home Price ($563,000)', 
             fontsize=13, fontweight='bold', color=primary_blue)
ax.set_xlim(0, 650)
ax.legend(loc='lower right', fontsize=9)
ax.grid(True, axis='x', linestyle='--', alpha=0.3)
ax.set_facecolor('#fafafa')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.invert_yaxis()

plt.tight_layout()
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/image7.svg', format='svg', bbox_inches='tight')
print("image7 saved!")
