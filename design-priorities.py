import matplotlib.pyplot as plt
import numpy as np

# Data - Design Feature Priorities (lower score = higher priority)
features = ['Private outdoor space', 'In-unit laundry', 'Pet-friendly design',
            'Adequate storage', 'High-speed internet', 'Parking', 'Energy efficiency']
ranks = ['1st', '2nd', '3rd', '4th', '5th', '6th', '7th']
scores = [2.87, 3.67, 3.67, 3.87, 4.22, 4.36, 4.45]
requirements = ['Essential - every unit needs patio/balcony',
                'Include washer/dryer hookups',
                'Allow pets, durable flooring',
                'Generous closets, built-ins',
                'Standard broadband adequate',
                'Minimal parking acceptable',
                'Standard systems sufficient']

# Colors - gradient from dark (high priority) to light (lower priority)
colors = ['#1a365d', '#2c5282', '#2c5282', '#3182ce', '#4299e1', '#63b3ed', '#90cdf4']

fig, ax = plt.subplots(figsize=(10, 6))

# Create horizontal bars (invert scores so higher priority = longer bar)
# Use 5 - score to flip the scale (lower score = higher priority = longer bar)
bar_values = [5 - s for s in scores]
bars = ax.barh(features, bar_values, color=colors, height=0.6, alpha=0.85)

# Add labels with rank and design requirement
for i, (bar, rank, score, req) in enumerate(zip(bars, ranks, scores, requirements)):
    # Rank on the left inside the bar
    ax.text(0.1, bar.get_y() + bar.get_height()/2,
            f'{rank}',
            va='center', ha='left', fontsize=10, fontweight='bold', color='white')
    # Requirement on the right
    ax.text(bar.get_width() + 0.05, bar.get_y() + bar.get_height()/2,
            req,
            va='center', ha='left', fontsize=9, color='#1a365d')

# Styling
ax.set_xlim(0, 4.5)
ax.set_xlabel('Priority Score (lower = higher priority)', fontsize=10)
ax.set_title('Resident Design Feature Priorities\nRanked by average importance score from housing survey',
             fontsize=13, fontweight='bold', color='#1a365d')
ax.invert_yaxis()
ax.grid(True, axis='x', linestyle='--', alpha=0.3)
ax.set_facecolor('#fafafa')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

# Custom x-axis labels
ax.set_xticks([0, 0.5, 1, 1.5, 2])
ax.set_xticklabels(['', 'Higher\nPriority', '', '', 'Lower\nPriority'])

plt.tight_layout()
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/design-priorities.svg', format='svg', bbox_inches='tight')
print("design-priorities.svg saved!")
