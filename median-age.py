import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# Data
years = [2000, 2010, 2020, 2025]
hinsdale_age = [47, 52, 54, 55]
colorado_age = [34.3, 36.1, 36.7, 37.5]  # State medians for comparison

# Colors matching the report theme
primary_blue = '#1a365d'
accent_blue = '#2c5282'
light_gray = '#e2e8f0'

fig, ax = plt.subplots(figsize=(8, 5))

# Plot both lines
ax.plot(years, hinsdale_age, color=primary_blue, linewidth=3, marker='o', markersize=10, label='Hinsdale County')
ax.plot(years, colorado_age, color=accent_blue, linewidth=2, marker='s', markersize=8, linestyle='--', label='Colorado')

# Add data labels for Hinsdale
for i, (year, age) in enumerate(zip(years, hinsdale_age)):
    ax.annotate(f'{age}', (year, age), textcoords="offset points", xytext=(0, 12), 
                ha='center', fontsize=11, fontweight='bold', color=primary_blue)

# Add data labels for Colorado
for i, (year, age) in enumerate(zip(years, colorado_age)):
    ax.annotate(f'{age}', (year, age), textcoords="offset points", xytext=(0, -18), 
                ha='center', fontsize=10, color=accent_blue)

# Highlight the gap in 2025
ax.annotate('', xy=(2025, 55), xytext=(2025, 37.5),
            arrowprops=dict(arrowstyle='<->', color='#718096', lw=1.5))
ax.annotate('17.5 year\ngap', xy=(2025, 46), xytext=(2028, 46),
            fontsize=10, color='#718096', va='center')

# Styling
ax.set_xlim(1998, 2032)
ax.set_ylim(30, 60)
ax.set_xlabel('Year', fontsize=11)
ax.set_ylabel('Median Age (years)', fontsize=11)
ax.set_title('Median Age: Hinsdale County vs. Colorado', fontsize=14, fontweight='bold', color=primary_blue)
ax.set_xticks(years)
ax.legend(loc='lower right', frameon=True)
ax.grid(True, linestyle='--', alpha=0.3)
ax.set_facecolor('#fafafa')

plt.tight_layout()
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/median-age.svg', format='svg', bbox_inches='tight')
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/median-age.png', format='png', dpi=150, bbox_inches='tight')
print("Chart saved!")
