import matplotlib.pyplot as plt
import numpy as np

# Data - Ownership Strategy Focus by AMI (horizontal bar version)
ami_bands = ['<80% AMI', '80-100% AMI', '100-120% AMI', '120-140% AMI', '>140% AMI']
households_pct = [67, 7, 5, 3, 16]

# Colors
primary_blue = '#1a365d'
colors = ['#718096', '#1a365d', '#2c5282', '#3182ce', '#718096']

fig, ax = plt.subplots(figsize=(10, 6))

# Create horizontal bars
bars = ax.barh(ami_bands, households_pct, color=colors, height=0.6)

# Add value labels (same pattern as image9)
labels = ['67% (255 HH) - Subsidy: $318-590k',
          '7% (27 HH) - Subsidy: $250k+',
          '5% (19 HH) - Subsidy: $200-250k',
          '3% (11 HH) - Subsidy: $150-200k',
          '16% (61 HH) - Subsidy: <$150k']

for bar, label in zip(bars, labels):
    width = bar.get_width()
    ax.annotate(label, xy=(width + 1, bar.get_y() + bar.get_height()/2),
                xytext=(3, 0), textcoords="offset points", ha='left', va='center',
                fontsize=10, fontweight='bold', color=primary_blue)

# Styling
ax.set_xlim(0, 95)
ax.set_xlabel('Percentage of Households', fontsize=11)
ax.set_title('Ownership Housing Strategy Focus by AMI\nTarget Zone: 80-140% AMI (15% of households, 57 HH)',
             fontsize=13, fontweight='bold', color=primary_blue)
ax.invert_yaxis()
ax.grid(True, axis='y', linestyle='--', alpha=0.3)
ax.set_facecolor('#fafafa')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/image11.svg', format='svg', bbox_inches='tight')
print("image11 saved!")
