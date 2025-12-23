import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import numpy as np

# Set up the figure - letter size, PORTRAIT
fig, ax = plt.subplots(figsize=(8.5, 11))

# Lead indicators
lead_colors = {
    'Joint': '#4a5568',
    'Town': '#3182ce',
    'County': '#38a169',
    'Both': '#805ad5',
    'Regional': '#ed8936'
}

# Data structure: {strategy: {phase: [(action_name, lead), ...]}}
data = {
    'Foundational': {
        'I': [('IGA', 'Joint'), ('Housing Coordinator', 'Joint'),
              ('Housing Trust Fund', 'Joint'), ('Housing Authority', 'Town')],
        'II': [],
        'III': []
    },
    'Strategy 1:\nPolicies &\nIncentives': {
        'I': [('Fast-Track Permitting', 'Both'), ('ADU Ordinance', 'Town'),
              ('STR Caps/Bans', 'County'), ('STR Licensing', 'County')],
        'II': [('Lease Incentives', 'County')],
        'III': []
    },
    'Strategy 2:\nOptimize\nExisting Stock': {
        'I': [('Acquisition/Rehab', 'Joint'), ('Preservation Fund', 'Joint')],
        'II': [('Anti-Displacement', 'Joint'), ('Emergency Repair', 'Joint'),
               ('Down Payment Assist.', 'Joint'), ('Weatherization', 'Joint')],
        'III': []
    },
    'Strategy 3:\nSustainable\nRevenue': {
        'I': [('Mill Levy', 'Joint')],
        'II': [('Inclusionary Zoning', 'Town'), ('Partnership Leverage', 'Joint')],
        'III': [('Impact/Linkage Fees', 'Joint')]
    },
    'Strategy 4:\nStrategic\nDevelopment': {
        'I': [('Land Banking', 'Joint')],
        'II': [('Lake Fork Dev.', 'Town'), ('Employer Partnerships', 'Joint')],
        'III': [('Workforce Dev.', 'Regional')]
    }
}

strategies = list(data.keys())
phases = ['I', 'II', 'III']

# Layout parameters - adjusted for portrait
row_height = 1.8
col_width = 2.15  # Wider phase columns
card_height = 0.28
card_width = 1.9  # Wider cards
card_spacing = 0.32
left_margin = 1.75  # Narrower strategy column
top_margin = 9.65  # Where strategy rows start (closer to phase labels)
column_top = 10.3  # Top of gray columns

# Draw title (compact, near top)
ax.text(4.25, 10.75, 'Lake City & Hinsdale County Housing Plan', fontsize=14, fontweight='bold',
        color='#1a365d', ha='center')
ax.text(4.25, 10.52, 'Actions to Initiate by Phase  |  10-Year Goal: 20-40 New Opportunities',
        fontsize=10, color='#4a5568', ha='center')

# Draw phase columns and headers (labels inside the gray, at top)
phase_labels = ['Phase I\n(0-6 mo)', 'Phase II\n(6-18 mo)', 'Phase III\n(18+ mo)']
phase_colors = ['#e2e8f0', '#f7fafc', '#e2e8f0']  # Light gray, lighter, light gray
for i, (phase, label) in enumerate(zip(phases, phase_labels)):
    x = left_margin + i * col_width + col_width/2
    # Phase column background
    rect = FancyBboxPatch((left_margin + i * col_width, 0.5), col_width, column_top - 0.5,
                          boxstyle="round,pad=0.02", facecolor=phase_colors[i],
                          edgecolor='#cbd5e0', linewidth=0.5, alpha=0.8)
    ax.add_patch(rect)
    # Phase label at top of column (inside gray)
    ax.text(x, column_top - 0.15, label, fontsize=10, fontweight='bold',
            ha='center', va='top', color='#1a365d')

# Draw strategy rows
strategy_colors_list = ['#1a365d', '#2b6cb0', '#38a169', '#d69e2e', '#9f7aea']

for row_idx, (strategy, phase_data) in enumerate(data.items()):
    y_base = top_margin - (row_idx + 1) * row_height

    # Strategy label with colored background (narrower)
    color = strategy_colors_list[row_idx]
    label_box = FancyBboxPatch((0.2, y_base + 0.1), 1.4, row_height - 0.2,
                                boxstyle="round,pad=0.05", facecolor=color,
                                edgecolor='none', alpha=0.9)
    ax.add_patch(label_box)

    # Strategy text
    ax.text(0.9, y_base + row_height/2, strategy, fontsize=9, fontweight='bold',
            ha='center', va='center', color='white', linespacing=1.1)

    # Draw action cards for each phase
    for phase_idx, phase in enumerate(phases):
        actions = phase_data[phase]
        x_base = left_margin + phase_idx * col_width + 0.12

        for action_idx, (action_name, lead) in enumerate(actions):
            y_card = y_base + row_height - 0.4 - action_idx * card_spacing

            # Card background
            card = FancyBboxPatch((x_base, y_card - card_height/2), card_width, card_height,
                                  boxstyle="round,pad=0.02", facecolor='white',
                                  edgecolor=color, linewidth=1.5)
            ax.add_patch(card)

            # Action name
            ax.text(x_base + 0.08, y_card, action_name, fontsize=8,
                    ha='left', va='center', color='#2d3748', fontweight='medium')

            # Lead indicator (small pill)
            lead_color = lead_colors.get(lead, '#718096')
            pill = FancyBboxPatch((x_base + card_width - 0.55, y_card - 0.09), 0.48, 0.18,
                                  boxstyle="round,pad=0.02", facecolor=lead_color,
                                  edgecolor='none', alpha=0.85)
            ax.add_patch(pill)
            ax.text(x_base + card_width - 0.31, y_card, lead, fontsize=6,
                    ha='center', va='center', color='white', fontweight='bold')

# Adaptive callout in Phase III column
callout_x = left_margin + 2 * col_width + 0.12
callout_y = 6.85
callout_width = col_width - 0.25
callout_height = 1.8  # Room for 6 lines

callout_box = FancyBboxPatch((callout_x, callout_y), callout_width, callout_height,
                              boxstyle="round,pad=0.02", facecolor='#f0f5ff',
                              edgecolor='#3182ce', linewidth=1, alpha=0.9)
ax.add_patch(callout_box)

# Big fonts, tight spacing
ax.text(callout_x + callout_width/2, callout_y + callout_height - 0.12,
        'Adaptive Plan', fontsize=12, fontweight='bold', ha='center', va='top', color='#1a365d')
ax.text(callout_x + callout_width/2, callout_y + callout_height - 0.45,
        'Priorities will shift\nbased on Phase I\nsuccesses, community\nresponse, and funding.\nAdjust based on\nreal-world results.',
        fontsize=10, ha='center', va='top', color='#4a5568', linespacing=1.15)

# Finalize
ax.set_xlim(0, 8.5)
ax.set_ylim(0, 11)
ax.set_aspect('equal')
ax.axis('off')

plt.tight_layout(pad=0.2)
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/strategy-matrix.svg',
            format='svg', bbox_inches='tight', dpi=150)
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/strategy-matrix.pdf',
            format='pdf', bbox_inches='tight', dpi=150)
print("strategy-matrix.svg and strategy-matrix.pdf saved!")
