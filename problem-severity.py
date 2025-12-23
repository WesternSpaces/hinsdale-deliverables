import matplotlib.pyplot as plt

# Data
categories = ['Most critical\nproblem', 'One of more\nserious problems', 'Minor problem', 'Not a problem']
percentages = [27, 51, 21, 1]
households = [103, 194, 80, 4]

# Colors - gradient from dark to light
colors = ['#1a365d', '#2c5282', '#4a5568', '#a0aec0']

fig, ax = plt.subplots(figsize=(8, 5))

# Create horizontal bar chart
bars = ax.barh(categories, percentages, color=colors, height=0.6)

# Add percentage and household labels
for bar, pct, hh in zip(bars, percentages, households):
    width = bar.get_width()
    ax.text(width + 1.5, bar.get_y() + bar.get_height()/2, f'{pct}%  (~{hh} households)', 
            va='center', ha='left', fontsize=11, fontweight='bold', color='#1a365d')

# Styling
ax.set_xlim(0, 75)
ax.set_xlabel('Percentage of Residents', fontsize=11)
ax.set_title('Community Recognition of Housing Problem Severity', fontsize=14, fontweight='bold', color='#1a365d')
ax.invert_yaxis()  # Most critical at top
ax.grid(True, axis='x', linestyle='--', alpha=0.3)
ax.set_facecolor('#fafafa')

# Add note about 78% viewing as serious/critical
ax.annotate('78% view housing as serious or critical',
            xy=(0.5, -0.18), xycoords='axes fraction',
            ha='center', fontsize=11, fontstyle='italic', color='#2c5282')

# Remove top and right spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/problem-severity.svg', format='svg', bbox_inches='tight')
print("Chart saved!")
