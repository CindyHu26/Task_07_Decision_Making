import matplotlib.pyplot as plt

# Data from cume.pdf
rebounds_su = 1157
rebounds_opp = 1136

# Plot bar chart
plt.figure(figsize=(5,4))
plt.bar(['Syracuse', 'Opponents'], [rebounds_su, rebounds_opp], color=['orange','gray'])
plt.title('Total Rebounds Comparison (2024–25 Season)')
plt.ylabel('Total Rebounds')
plt.tight_layout()

rebounds_path = "rebounds_comparison.png"
plt.savefig(rebounds_path)
plt.close()

rebounds_path
