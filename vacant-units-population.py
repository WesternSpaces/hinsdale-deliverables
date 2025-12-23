import matplotlib.pyplot as plt
import numpy as np

# Data from SDO - Hinsdale County totals (Lake City + Unincorporated)
years = [2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023]

# Lake City + Unincorporated combined
population = [843, 835, 831, 825, 819, 813, 809, 804, 801, 797, 792, 778, 779, 772]
vacant_units = [937, 913, 917, 919, 922, 925, 929, 934, 940, 946, 954, 969, 971, 985]

# Colors matching the report theme
primary_blue = '#1a365d'
accent_blue = '#2c5282'
secondary_blue = '#3182ce'
gray = '#718096'

fig, ax1 = plt.subplots(figsize=(8, 5))

# Plot vacant units on primary axis
line1 = ax1.plot(years, vacant_units, color=secondary_blue, linewidth=3, marker='o', markersize=8, label='Vacant Housing Units')
ax1.set_xlabel('Year', fontsize=11)
ax1.set_ylabel('Vacant Housing Units', fontsize=11, color=secondary_blue)
ax1.tick_params(axis='y', labelcolor=secondary_blue)
ax1.set_ylim(850, 1050)

# Create second y-axis for population
ax2 = ax1.twinx()
line2 = ax2.plot(years, population, color=primary_blue, linewidth=3, marker='s', markersize=8, label='Total Population')
ax2.set_ylabel('Total Population', fontsize=11, color=primary_blue)
ax2.tick_params(axis='y', labelcolor=primary_blue)
ax2.set_ylim(700, 900)

# Add data labels at start and end for vacant units
ax1.annotate(f'{vacant_units[0]}', (years[0], vacant_units[0]), textcoords="offset points",
             xytext=(-15, 10), ha='center', fontsize=10, fontweight='bold', color=secondary_blue)
ax1.annotate(f'{vacant_units[-1]}', (years[-1], vacant_units[-1]), textcoords="offset points",
             xytext=(15, 10), ha='center', fontsize=10, fontweight='bold', color=secondary_blue)

# Add data labels at start and end for population
ax2.annotate(f'{population[0]}', (years[0], population[0]), textcoords="offset points",
             xytext=(-15, -15), ha='center', fontsize=10, fontweight='bold', color=primary_blue)
ax2.annotate(f'{population[-1]}', (years[-1], population[-1]), textcoords="offset points",
             xytext=(15, -15), ha='center', fontsize=10, fontweight='bold', color=primary_blue)

# Add trend annotations
pop_change = population[-1] - population[0]
vacant_change = vacant_units[-1] - vacant_units[0]
ax1.annotate(f'Vacant units: +{vacant_change} (+{vacant_change/vacant_units[0]*100:.0f}%)',
             xy=(2016.5, 1020), fontsize=10, color=secondary_blue, fontweight='bold')
ax1.annotate(f'Population: {pop_change} ({pop_change/population[0]*100:.0f}%)',
             xy=(2016.5, 1000), fontsize=10, color=primary_blue, fontweight='bold')

# Title and styling
ax1.set_title('Vacant Housing Units vs. Population\nHinsdale County 2010-2023',
              fontsize=14, fontweight='bold', color=primary_blue, pad=15)
ax1.set_xticks([2010, 2012, 2014, 2016, 2018, 2020, 2022])
ax1.grid(True, linestyle='--', alpha=0.3)
ax1.set_facecolor('#fafafa')
ax1.spines['top'].set_visible(False)

# Combined legend
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc='lower left', frameon=True)

plt.tight_layout()
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/vacant-units-population.svg', format='svg', bbox_inches='tight')
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/output/assets/images/vacant-units-population.svg', format='svg', bbox_inches='tight')
print("Chart saved!")
