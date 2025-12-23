import matplotlib.pyplot as plt
import numpy as np

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

# Left: Staffing Plans donut chart
labels = ['Maintain\ncurrent levels', 'Plan to\nincrease', 'Plan to\nreduce']
sizes = [57, 33, 10]
colors = ['#2b6cb0', '#48bb78', '#e53e3e']
explode = (0, 0.05, 0)

wedges, texts, autotexts = ax1.pie(sizes, explode=explode, labels=labels, colors=colors,
                                    autopct='%1.0f%%', startangle=90,
                                    pctdistance=0.75, labeldistance=1.15,
                                    wedgeprops=dict(width=0.5, edgecolor='white'))

for autotext in autotexts:
    autotext.set_fontsize(12)
    autotext.set_fontweight('bold')
    autotext.set_color('white')

for text in texts:
    text.set_fontsize(9)

ax1.set_title('Employer 5-Year Staffing Plans', fontsize=12, fontweight='bold', color='#1a365d', pad=10)

# Right: Housing Assistance bar
categories = ['Provide Housing\nAssistance', 'No Housing\nAssistance']
values = [43, 57]
colors2 = ['#2b6cb0', '#cbd5e0']

bars = ax2.barh(categories, values, color=colors2, height=0.5)

# Add value labels
for bar, val in zip(bars, values):
    width = bar.get_width()
    ax2.text(width + 2, bar.get_y() + bar.get_height()/2,
            f'{val}%', va='center', ha='left', fontsize=12, fontweight='bold',
            color='#1a365d')

ax2.set_xlim(0, 75)
ax2.set_title('Employers Already Investing\nin Worker Housing', fontsize=12, fontweight='bold', color='#1a365d', pad=10)
ax2.set_facecolor('#fafafa')
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)
ax2.spines['bottom'].set_visible(False)
ax2.set_xticks([])

# Add annotation
ax2.annotate('43% of employers provide\nhousing assistance—\nan extraordinary measure\nindicating market failure',
            xy=(43, 0.7), xycoords=('data', 'axes fraction'),
            fontsize=8, fontstyle='italic', color='#4a5568',
            ha='center')

plt.tight_layout()
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/employer-outlook.svg', format='svg', bbox_inches='tight')
print("employer-outlook.svg saved!")
