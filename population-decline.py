import matplotlib.pyplot as plt
import numpy as np

# Data points
years = [2010, 2015, 2020, 2025, 2029]
population = [843, 820, 805, 774, 771]  # 2029 projected at -0.1%/year

# Calculate the decline
total_decline = 843 - 774
pct_decline = (total_decline / 843) * 100

fig, ax = plt.subplots(figsize=(8, 4.5))

# Plot the historical data
ax.plot(years[:4], population[:4], 'o-', color='#2b6cb0', linewidth=2.5,
        markersize=10, label='Historical', markerfacecolor='#2b6cb0')

# Plot the projected data (dashed)
ax.plot(years[3:], population[3:], 'o--', color='#718096', linewidth=2,
        markersize=8, label='Projected', markerfacecolor='white', markeredgecolor='#718096')

# Add data labels
for i, (year, pop) in enumerate(zip(years, population)):
    offset = 15 if i < 4 else 10
    ax.annotate(f'{pop}', (year, pop), textcoords="offset points",
                xytext=(0, offset), ha='center', fontsize=11, fontweight='bold',
                color='#1a365d')

# Add period change annotations
period_changes = ['-2.7%', '-1.8%', '-3.9%']
midpoints = [(2010+2015)/2, (2015+2020)/2, (2020+2025)/2]
mid_pops = [(843+820)/2, (820+805)/2, (805+774)/2]

for mid_x, mid_y, change in zip(midpoints, mid_pops, period_changes):
    ax.annotate(change, (mid_x, mid_y - 15), ha='center', fontsize=9,
                color='#c53030', fontstyle='italic')

# Styling
ax.set_xlabel('Year', fontsize=11)
ax.set_ylabel('Population', fontsize=11)
ax.set_title('Hinsdale County Population Decline\n8% loss since 2010 — a housing-driven exodus',
             fontsize=12, fontweight='bold', color='#1a365d')
ax.set_xlim(2008, 2031)
ax.set_ylim(750, 870)
ax.grid(True, linestyle='--', alpha=0.3)
ax.set_facecolor('#fafafa')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.legend(loc='upper right', framealpha=0.9)

# Add shaded area to show decline
ax.fill_between(years[:4], population[:4], 750, alpha=0.1, color='#2b6cb0')

plt.tight_layout()
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/population-decline.svg', format='svg', bbox_inches='tight')
print("population-decline.svg saved!")
