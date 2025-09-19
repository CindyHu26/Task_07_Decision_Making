import matplotlib.pyplot as plt

# Create visuals directory and plot example chart
quarters = ['Q1', 'Q2', 'Q3', 'Q4']
syr = [533, 485, 568, 523]
opp = [514, 482, 591, 548]

plt.figure(figsize=(6,4))
plt.plot(quarters, syr, marker='o', label='Syracuse')
plt.plot(quarters, opp, marker='o', label='Opponents')
plt.title('Points Scored by Quarter (2024–25 Season)')
plt.ylabel('Total Points (Season)')
plt.xlabel('Quarter')
plt.legend()
plt.tight_layout()

visuals_path = "points_by_quarter.png"
plt.savefig(visuals_path)
plt.close()

visuals_path
