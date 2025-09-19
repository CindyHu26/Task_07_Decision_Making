import matplotlib.pyplot as plt

# Data from cume.pdf
fg_su = 803/1923
fg_opp = 800/1885

# Plot bar chart
plt.figure(figsize=(5,4))
plt.bar(['Syracuse', 'Opponents'], [fg_su, fg_opp], color=['orange','gray'])
plt.title('Field Goal Percentage (2024–25 Season)')
plt.ylabel('FG%')
plt.ylim(0,1)
plt.tight_layout()

fg_path = "fg_percentage_comparison.png"
plt.savefig(fg_path)
plt.close()

fg_path
