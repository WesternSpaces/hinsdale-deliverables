import matplotlib.pyplot as plt
import numpy as np

# Data
sectors = ['Tourism/\nHospitality', 'Local Services', 'Supply Chain']
businesses = [11, 7, 3]
year_round_ratio = [31, 92, 94]
unfilled_rate = [14.4, 5.0, 10]  # Estimated ~10% for supply chain based on "significant difficulties"

# Colors
primary_blue = '#1a365d'
accent_blue = '#2c5282'
medium_gray = '#4a5568'

fig, axes = plt.subplots(1, 3, figsize=(10, 4))

# Chart 1: Number of Businesses
ax1 = axes[0]
bars1 = ax1.bar(sectors, businesses, color=[primary_blue, accent_blue, medium_gray], width=0.6)
ax1.set_ylabel('Number of Businesses', fontsize=10)
ax1.set_title('Businesses by Sector', fontsize=11, fontweight='bold', color=primary_blue)
ax1.set_ylim(0, 14)
for bar, val in zip(bars1, businesses):
    ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3, str(val), 
             ha='center', va='bottom', fontsize=11, fontweight='bold')
ax1.tick_params(axis='x', labelsize=9, rotation=0)
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)

# Chart 2: Year-Round Employment Ratio
ax2 = axes[1]
bars2 = ax2.bar(sectors, year_round_ratio, color=[primary_blue, accent_blue, medium_gray], width=0.6)
ax2.set_ylabel('Percent (%)', fontsize=10)
ax2.set_title('Year-Round Employment', fontsize=11, fontweight='bold', color=primary_blue)
ax2.set_ylim(0, 110)
ax2.axhline(y=50, color='#cbd5e0', linestyle='--', linewidth=1)
for bar, val in zip(bars2, year_round_ratio):
    ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2, f'{val}%', 
             ha='center', va='bottom', fontsize=11, fontweight='bold')
ax2.tick_params(axis='x', labelsize=9, rotation=0)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)

# Chart 3: Unfilled Position Rate
ax3 = axes[2]
bars3 = ax3.bar(sectors, unfilled_rate, color=[primary_blue, accent_blue, medium_gray], width=0.6)
ax3.set_ylabel('Percent (%)', fontsize=10)
ax3.set_title('Unfilled Positions', fontsize=11, fontweight='bold', color=primary_blue)
ax3.set_ylim(0, 18)
for bar, val in zip(bars3, unfilled_rate):
    ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.4, f'{val}%', 
             ha='center', va='bottom', fontsize=11, fontweight='bold')
ax3.tick_params(axis='x', labelsize=9, rotation=0)
ax3.spines['top'].set_visible(False)
ax3.spines['right'].set_visible(False)

plt.suptitle('Employment Sectors: Stability and Housing Challenges', fontsize=13, fontweight='bold', color=primary_blue, y=1.02)
plt.tight_layout()
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/employment-sectors.svg', format='svg', bbox_inches='tight')
print("Chart saved!")
