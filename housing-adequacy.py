import matplotlib.pyplot as plt

# Data
categories = ['Poor housing\nconditions', 'Housing costs\ntoo expensive', 'Need more\nbedrooms', 'Overcrowded\nhousing']
percentages = [95, 90, 20, 14]
households = [360, 340, 76, 53]

# Colors - gradient from dark to light
colors = ['#1a365d', '#2c5282', '#4a5568', '#718096']

fig, ax = plt.subplots(figsize=(8, 5))

# Create horizontal bar chart
bars = ax.barh(categories, percentages, color=colors, height=0.6)

# Add percentage and household labels
for bar, pct, hh in zip(bars, percentages, households):
    width = bar.get_width()
    ax.text(width + 1.5, bar.get_y() + bar.get_height()/2, f'{pct}%  (~{hh} households)', 
            va='center', ha='left', fontsize=11, fontweight='bold', color='#1a365d')

# Styling
ax.set_xlim(0, 115)
ax.set_xlabel('Percentage of Residents', fontsize=11)
ax.set_title('Housing Adequacy Issues', fontsize=14, fontweight='bold', color='#1a365d')
ax.invert_yaxis()  # Highest at top
ax.grid(True, axis='x', linestyle='--', alpha=0.3)
ax.set_facecolor('#fafafa')

# Remove top and right spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/housing-adequacy.svg', format='svg', bbox_inches='tight')
print("Chart saved!")
