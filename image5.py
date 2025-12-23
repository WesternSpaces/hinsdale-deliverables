import matplotlib.pyplot as plt
import numpy as np

# Data - Seasonal Employment Pattern
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
# Approximated from the SVG curve - off-season ~465, peak ~650
jobs = [465, 520, 500, 485, 475, 650, 640, 630, 485, 475, 470, 465]

# Colors
primary_blue = '#1a365d'
accent_blue = '#2c5282'
peak_color = '#c53030'

fig, ax = plt.subplots(figsize=(10, 5))

# Plot line
ax.plot(months, jobs, color=primary_blue, linewidth=2.5, marker='o', markersize=6)

# Highlight peak months
for i, (m, j) in enumerate(zip(months, jobs)):
    if m in ['Jun', 'Jul', 'Aug']:
        ax.plot(m, j, 'o', color=peak_color, markersize=10, zorder=5)

# Fill under curve for peak season
peak_indices = [5, 6, 7]  # Jun, Jul, Aug
ax.fill_between(months[5:8], jobs[5:8], alpha=0.2, color=peak_color)

# Add annotations
ax.annotate('Peak: 650 jobs', xy=('Jun', 650), xytext=('Apr', 670),
            fontsize=10, fontweight='bold', color=peak_color,
            arrowprops=dict(arrowstyle='->', color=peak_color, lw=1.5))
ax.annotate('Off-season: ~465 jobs', xy=('Jan', 465), xytext=('Feb', 430),
            fontsize=10, fontweight='bold', color=accent_blue)

# Styling
ax.set_ylim(400, 700)
ax.set_ylabel('Number of Jobs', fontsize=11)
ax.set_title('Hinsdale County Seasonal Employment Pattern\n40% Summer Employment Surge (185 Additional Jobs at Peak)', 
             fontsize=13, fontweight='bold', color=primary_blue)
ax.grid(True, linestyle='--', alpha=0.3)
ax.set_facecolor('#fafafa')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

# Add shaded region label
ax.text(6, 550, 'Peak\nSeason', ha='center', fontsize=9, color=peak_color, fontstyle='italic')

plt.tight_layout()
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/image5.svg', format='svg', bbox_inches='tight')
print("image5 saved!")
