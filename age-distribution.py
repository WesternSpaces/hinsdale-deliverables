import matplotlib.pyplot as plt

# Data
age_groups = ['0-17', '18-34', '35-54', '55-64', '65+']
percentages = [11, 17, 29, 18, 25]
implications = [
    'Small school-age population;\nfamily-oriented units needed',
    'Seasonal workforce & remote\nworkers; flexible rentals',
    'Core workforce; stable\nfamily housing options',
    'Early retirees; lower-\nmaintenance housing',
    'Growing cohort; accessible,\nage-friendly design'
]

# Colors matching the report theme
colors = ['#1a365d', '#2c5282', '#3182ce', '#4a5568', '#718096']

fig, ax = plt.subplots(figsize=(9, 5.5))

# Create horizontal bar chart
bars = ax.barh(age_groups, percentages, color=colors, height=0.6)

# Add percentage labels on bars and implications to the right
for bar, pct, impl in zip(bars, percentages, implications):
    width = bar.get_width()
    # Percentage label
    ax.text(width + 1, bar.get_y() + bar.get_height()/2, f'{pct}%',
            va='center', ha='left', fontsize=12, fontweight='bold', color='#1a365d')
    # Implication text
    ax.text(width + 6, bar.get_y() + bar.get_height()/2, impl,
            va='center', ha='left', fontsize=9, color='#4a5568')

# Styling
ax.set_xlim(0, 70)
ax.set_xlabel('Share of Population', fontsize=11)
ax.set_title('Age Distribution and Housing Implications', fontsize=14, fontweight='bold', color='#1a365d')
ax.invert_yaxis()  # Oldest at bottom
ax.grid(True, axis='x', linestyle='--', alpha=0.3)
ax.set_facecolor('#fafafa')

# Remove top and right spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/age-distribution.svg', format='svg', bbox_inches='tight')
print("Chart saved!")
