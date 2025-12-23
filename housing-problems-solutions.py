import matplotlib.pyplot as plt

# Data
problems = [
    'Homes "too small"',
    'Needed repairs',
    "Can't afford repairs",
    'STR disturbances',
    'Accessibility needs'
]
percentages = [8, 6, 4, 4, 4]
solutions = [
    'Focus on storage, not square footage',
    'Durable materials, quality construction',
    'Low-maintenance systems',
    'Site selection away from STR areas',
    'Universal design features'
]

# Colors matching the report theme
colors = ['#1a365d', '#2c5282', '#3182ce', '#4299e1', '#718096']

fig, ax = plt.subplots(figsize=(9, 5))

# Create horizontal bar chart
bars = ax.barh(problems, percentages, color=colors, height=0.6)

# Add percentage labels and solutions
for bar, pct, solution in zip(bars, percentages, solutions):
    width = bar.get_width()
    # Percentage label
    ax.text(width + 0.3, bar.get_y() + bar.get_height()/2, f'{pct}%',
            va='center', ha='left', fontsize=11, fontweight='bold', color='#1a365d')
    # Solution text
    ax.text(width + 2.5, bar.get_y() + bar.get_height()/2, f'→ {solution}',
            va='center', ha='left', fontsize=9, color='#4a5568')

# Styling
ax.set_xlim(0, 22)
ax.set_xlabel('Percentage of Households Reporting', fontsize=11)
ax.set_title('Housing Problems and Design Solutions', fontsize=14, fontweight='bold', color='#1a365d')
ax.invert_yaxis()
ax.grid(True, axis='x', linestyle='--', alpha=0.3)
ax.set_facecolor('#fafafa')

# Remove top and right spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/housing-problems-solutions.svg', format='svg', bbox_inches='tight')
print("Chart saved!")
