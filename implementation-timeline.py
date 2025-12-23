import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

fig, ax = plt.subplots(figsize=(10, 5.5))

# Colors
phase1_color = '#1a365d'
phase2_color = '#2c5282'
phase3_color = '#3182ce'

# Phase bars - based on joint session: months not years
# Phase I: 0-6 mo, Phase II: 6-18 mo, Phase III: 18+ mo
phases = [
    ('Phase I\n(0-6 months)', 0, 6, phase1_color),
    ('Phase II\n(6-18 months)', 6, 18, phase2_color),
    ('Phase III\n(18+ months)', 18, 36, phase3_color),
]

y_phase = 3.5
for label, start, end, color in phases:
    ax.barh(y_phase, end - start, left=start, height=0.7, color=color, alpha=0.9)
    ax.text((start + end) / 2, y_phase, label, ha='center', va='center',
            fontsize=9, fontweight='bold', color='white')

# Note about adaptive phasing
ax.text(18, 1.6, 'Phase II and III priorities adapt based on Phase I outcomes,\ncommunity response, and funding opportunities.',
        ha='center', va='top', fontsize=8, color='#4a5568', style='italic')

# Axis formatting
ax.set_xlim(-1, 37)
ax.set_ylim(1.2, 5)
ax.set_xlabel('Months from Plan Adoption', fontsize=11)
ax.set_xticks([0, 6, 12, 18, 24, 30, 36])
ax.set_yticks([])
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(False)
ax.set_facecolor('#fafafa')

# Title
ax.set_title('Implementation Roadmap', fontsize=14, fontweight='bold', color='#1a365d', pad=15)

plt.tight_layout()
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/implementation-timeline.svg', format='svg', bbox_inches='tight')
print("Chart saved!")
