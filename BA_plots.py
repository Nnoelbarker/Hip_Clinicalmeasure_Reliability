import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


file_path = r"C:\Users\mbznn\Documents\Hip_publication\Full_Dataset.xlsx"
df = pd.read_excel(file_path)

measures = ['NS', 'ER', 'IR']
rater_types = ['Intra-rater', 'Inter-rater']
subplot_labels = ['1A', '1B', '2A', '2B', '3A', '3B']


fig, axes = plt.subplots(nrows=3, ncols=2, figsize=(14, 12))
fig.subplots_adjust(hspace=0.4, wspace=0.3)

label_idx = 0
for i, m in enumerate(measures):
    for j, rater in enumerate(rater_types):
        ax = axes[i, j]


        if rater == 'Intra-rater':
            x = df[f'{m}_M1']
            y = df[f'{m}_M3']
        else:
            x = df[f'{m}_M1']
            y = df[f'{m}_M2']

        mean = np.mean([x, y], axis=0)
        diff = x - y
        md = np.mean(diff)
        sd = np.std(diff)
        loa_upper = md + 1.96 * sd
        loa_lower = md - 1.96 * sd

        ax.scatter(mean, diff, alpha=0.6)
        ax.axhline(md, color='gray', linestyle='--')
        ax.axhline(loa_upper, color='red', linestyle='--')
        ax.axhline(loa_lower, color='red', linestyle='--')


        ax.set_title(f'{m} {rater}', fontname='Times New Roman', fontsize=12)
        ax.set_xlabel('Mean of Measures', fontname='Times New Roman')
        ax.set_ylabel('Difference of Measures', fontname='Times New Roman')
        ax.tick_params(axis='both', labelsize=10)


        ax.text(0.02, 0.02, subplot_labels[label_idx], transform=ax.transAxes,
                fontname='Times New Roman', fontsize=12, fontweight='bold',
                verticalalignment='bottom', horizontalalignment='left')
        label_idx += 1

plt.tight_layout()
plt.show()
