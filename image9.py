import matplotlib.pyplot as plt
import numpy as np

# Data - Ownership Housing Mismatch
price_ranges = ['Under\n$245k', '$245k-\n$306k', '$306k-\n$368k', '$368k-\n$459k', 'Above\n$459k']
ami_labels = ['<80% AMI', '80-100%', '100-120%', '120-150%', '>150% AMI']
households_pct = [36, 25, 8, 9, 8]  # % of households
listings_pct = [12, 15, 15, 24, 75]  # % of listings

# Colors
primary_blue = '#1a365d'
accent_gold = '#d69e2e'

fig, ax = plt.subplots(figsize=(10, 6))

x = np.arange(len(price_ranges))
width = 0.35

# Create grouped bars
bars1 = ax.bar(x - width/2, households_pct, width, label='Households (Demand)', color=primary_blue, alpha=0.8)
bars2 = ax.bar(x + width/2, listings_pct, width, label='Listings (Supply)', color=accent_gold, alpha=0.8)

# Add value labels
for bar in bars1:
    height = bar.get_height()
    ax.annotate(f'{int(height)}%', xy=(bar.get_x() + bar.get_width()/2, height),
                xytext=(0, 3), textcoords="offset points", ha='center', va='bottom', 
                fontsize=10, fontweight='bold', color=primary_blue)
                
for bar in bars2:
    height = bar.get_height()
    ax.annotate(f'{int(height)}%', xy=(bar.get_x() + bar.get_width()/2, height),
                xytext=(0, 3), textcoords="offset points", ha='center', va='bottom', 
                fontsize=10, fontweight='bold', color='#996515')

# Add shortage/surplus annotations - positioned above the taller bar
gaps = [h - l for h, l in zip(households_pct, listings_pct)]
for i, gap in enumerate(gaps):
    max_height = max(households_pct[i], listings_pct[i])
    if gap > 0:
        ax.annotate(f'Shortage: {gap}%', xy=(i, max_height + 8), ha='center', fontsize=9,
                   color='#c53030', fontweight='bold')
    elif gap < 0:
        ax.annotate(f'Surplus: {abs(gap)}%', xy=(i, max_height + 8), ha='center', fontsize=9,
                   color='#2f855a', fontweight='bold')

# Styling
ax.set_ylabel('Percentage', fontsize=11)
ax.set_title("Hinsdale County's Ownership Housing Mismatch\nWhat People Can Afford vs. What's Available", 
             fontsize=13, fontweight='bold', color=primary_blue)
ax.set_xticks(x)
ax.set_xticklabels(price_ranges, fontsize=9)
ax.legend(loc='upper left', fontsize=10)
ax.set_ylim(0, 85)
ax.grid(True, axis='y', linestyle='--', alpha=0.3)
ax.set_facecolor('#fafafa')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

# Add AMI labels below
for i, ami in enumerate(ami_labels):
    ax.text(i, -8, ami, ha='center', fontsize=8, color='#666666')

plt.tight_layout()
plt.savefig('/Users/sarah/Documents/Western Spaces/Claude/lakecity-housing/report/workingdoc/quarto-report-template/assets/images/image9.svg', format='svg', bbox_inches='tight')
print("image9 saved!")
