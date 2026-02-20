import statsmodels.api as sm
import statsmodels.formula.api as smf
import pandas as pd
from statsmodels.stats.anova import AnovaRM
from statsmodels.formula.api import ols
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.graphics.factorplots import interaction_plot
import pingouin as pg


stat_data = pd.read_csv('/Users/quavo/learnpython/stats/data/2x2rm_wide.csv')


grand_mean = (stat_data[['vib_fatigue','vib_nofatigue', 'novib_fatigue','novib_nofatigue']].sum().sum()) / 40

# sum of squre total 
ss_total = ((stat_data[['vib_fatigue','vib_nofatigue', 'novib_fatigue','novib_nofatigue']] - grand_mean)**2).sum().sum()
#sum of square for vibration
ss_a = 20*((((stat_data[['vib_fatigue','vib_nofatigue']].mean(axis=1).mean(axis=0)) - grand_mean)**2)
+ (((stat_data[['novib_fatigue','novib_nofatigue']].mean(axis=1).mean(axis=0)) - grand_mean)**2))
print(ss_a)

#sum of square for exercise 
ss_b = 20*((((stat_data[['vib_nofatigue','novib_nofatigue']].mean(axis=1).mean(axis=0)) - grand_mean)**2)
+ (((stat_data[['novib_fatigue','vib_fatigue']].mean(axis=1).mean(axis=0)) - grand_mean)**2))
print(ss_b)


## ss between subjects 
ss_between_sub = 4*((stat_data[['vib_fatigue','vib_nofatigue', 'novib_fatigue','novib_nofatigue']].mean(axis=1) - grand_mean)**2).sum()

ss_withincond = ss_total - ss_between_sub

ss_cells = 10 * ((stat_data[['vib_fatigue','vib_nofatigue', 'novib_fatigue','novib_nofatigue']].mean(axis=0) -grand_mean)**2).sum()
print(ss_cells)


ss_interac = ss_cells - ss_a-ss_b
print(ss_interac)

ss_error_total = ss_withincond -ss_a-ss_b-ss_interac

#across vib.
ss_error_a = 2*(((((stat_data[['vib_fatigue','vib_nofatigue']].mean(axis=1))-grand_mean)**2) 
+ (((stat_data[['novib_fatigue','novib_nofatigue']].mean(axis=1))-grand_mean)**2)).sum()-ss_between_sub)
print(ss_error_a)

print(ss_error_total)
# print(ss_interac)
# read df
# Ensure data is in long format
# df = pd.read_csv('/Users/quavo/learnpython/stats/data/2x2rm_long.csv')
# df

# Create a dummy dataset for 10 subjects
# 2x2 Design: Factor A (Time: Morning/Night) x Factor B (Drug: Caffeine/Placebo)

# data = {
#     'Subject': [],
#     'Time': [],
#     'Drug': [],
#     'Score': []
# }

# # Generate synthetic data
# np.random.seed(42) # ensures we get same numbers every time
# n_subjects = 10

# for sub in range(1, n_subjects + 1):
#     # Subject baseline speed (some people are just faster)
#     baseline = np.random.normal(300, 20)
    
#     # Condition 1: Morning + Placebo
#     data['Subject'].append(sub)
#     data['Time'].append('Morning')
#     data['Drug'].append('Placebo')
#     data['Score'].append(baseline + np.random.normal(0, 10))
    
#     # Condition 2: Morning + Caffeine
#     data['Subject'].append(sub)
#     data['Time'].append('Morning')
#     data['Drug'].append('Caffeine')
#     data['Score'].append(baseline - 30 + np.random.normal(0, 10)) # Caffeine makes them faster (lower score)
    
#     # Condition 3: Night + Placebo
#     data['Subject'].append(sub)
#     data['Time'].append('Night')
#     data['Drug'].append('Placebo')
#     data['Score'].append(baseline + 50 + np.random.normal(0, 10)) # Night makes them slower
    
#     # Condition 4: Night + Caffeine
#     data['Subject'].append(sub)
#     data['Time'].append('Night')
#     data['Drug'].append('Caffeine')
#     data['Score'].append(baseline + 50 - 10 + np.random.normal(0, 10)) # Caffeine helps less at night

# df = pd.DataFrame(data)

# # Print the first few rows to verify "Long Format"
# print("Data Preview (Long Format):")
# print(df.head(8))



# ### interaction plot 
# # fig = interaction_plot(
# #     x = df['Time'],
# #     trace = df['Drug'], # x axis 
# #     response = df['Score'], # y axius 
# #     colors = ['red', 'blue'],
# #     markers = ['D', '^'],
# #     # ms =10
# # )

# # plt.show()


# ## us ANOVA rm class
# #data = df
# # depvar = column w numbers 
# # subject: column identifying subjecty
# # within = listof repeated factors ['fac1', 'fac2']

# #1. initialize the model 
# # aovrm = AnovaRM(df, depvar = 'Score', subject = 'Subject', within=['Time', 'Drug'])

# #fit model 
# # res = aovrm.fit()

# #print 
# # print(res)

# ##### run with pinguin package 
# # df.to_csv('output.csv')

# # df = pg.read_dataset('/Users/quavo/learnpython/stats/output.csv')
# # new_df = pd.read_csv('/Users/quavo/learnpython/stats/data/2x2rm_long.csv')
# # # print(new_df)
# # aov_table = pg.rm_anova(new_df, dv = 'error', subject = 'subject', within=['vibration', 'fatigue'])
# # print(aov_table)