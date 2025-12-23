import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# Data
categories = ['Vacant/Seasonal\n(985 units)', 'Occupied Year-Round\n(380 units)']
values = [985, 380]
total = 1365

# Colors matching the report theme
colors = ['#718096', '#1a365d']

fig, ax = plt.subplots(figsize=(8, 5))

# Create donut chart
wedges, texts, autotexts = ax.pie(values, labels=None, autopct='%1.0f%%',
                                   colors=colors, startangle=90,
                                   wedgeprops=dict(width=0.5, edgecolor='white'),
                                   pctdistance=0.75,
                                   textprops={'fontsize': 14, 'fontweight': 'bold', 'color': 'white'})

# Center text
ax.text(0, 0, f'{total:,}\nTotal Units', ha='center', va='center',
        fontsize=16, fontweight='bold', color='#1a365d')

# Title
ax.set_title('Housing Inventory: Limited Year-Round Availability',
             fontsize=14, fontweight='bold', color='#1a365d', pad=20)

# Legend
legend_labels = [
    'Vacant/Seasonal (72%)\nSecond homes, STRs, seasonal properties',
    'Occupied Year-Round (28%)\nAvailable for permanent residents'
]
legend_patches = [mpatches.Patch(color=colors[0], label=legend_labels[0]),
                  mpatches.Patch(color=colors[1], label=legend_labels[1])]
ax.legend(handles=legend_patches, loc='center left', bbox_to_anchor=(1, 0.5),
          fontsize=10, frameon=False)

plt.tight_layout()
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/housing-inventory.svg', format='svg', bbox_inches='tight')
print("Chart saved!")
