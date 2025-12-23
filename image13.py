import matplotlib.pyplot as plt
import numpy as np

# Data - Strategic Focus on Households (from survey of 97 respondents)
# Converting Venn diagram to stacked bar showing overlap categories
categories = ['Cost-Burdened\n(>30% on housing)', 'Current Renters', 'Income <$75k', 'Combined Target\nPopulation']
counts = [31, 20, 45, 58]
percentages = [40, 26, 58, 75]

# Colors
colors = ['#c53030', '#2c5282', '#d69e2e', '#1a365d']

fig, ax = plt.subplots(figsize=(9, 5))

# Create horizontal bars
bars = ax.barh(categories, counts, color=colors, height=0.6, alpha=0.8)

# Add labels
for bar, cnt, pct in zip(bars, counts, percentages):
    width = bar.get_width()
    ax.text(width + 1, bar.get_y() + bar.get_height()/2, 
            f'{cnt} households ({pct}%)', 
            va='center', ha='left', fontsize=11, fontweight='bold', color='#1a365d')

# Styling
ax.set_xlim(0, 80)
ax.set_xlabel('Number of Households (of 97 Survey Respondents)', fontsize=11)
ax.set_title('Strategic Focus: Target Population for Workforce Housing\n75% of surveyed households qualify for assistance', 
             fontsize=13, fontweight='bold', color='#1a365d')
ax.invert_yaxis()
ax.grid(True, axis='x', linestyle='--', alpha=0.3)
ax.set_facecolor('#fafafa')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

# Highlight the combined target
bars[-1].set_edgecolor('#1a365d')
bars[-1].set_linewidth(2)

plt.tight_layout()
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/image13.svg', format='svg', bbox_inches='tight')
print("image13 saved!")
