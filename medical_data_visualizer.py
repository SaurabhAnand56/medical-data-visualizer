import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# Import the data from medical_examination.csv and assign it to the df variable
df = pd.read_csv('medical_examination.csv')

# Add an overweight column to the dataframe
# BMI = weight (kg) / (height (m))^2
# Convert height from centimeters to meters and calculate BMI
df['overweight'] = (df['weight'] / ((df['height']/100) ** 2) > 25).astype(int)

# Normalize data so 0 always represents lack of the disease and 1 represents presence of the disease
# For cholesterol and glucose, set values to 0 if they are less than or equal to 1, otherwise set to 1
df['cholesterol'] = (df['cholesterol'] > 1).astype(int)
df['gluc'] = (df['gluc'] > 1).astype(int)

# Draw Categorical Plot
def draw_cat_plot():
    # Create a copy for the categorical data
    df_cat = df.copy()
    
    # Melt the dataframe to long format
    # Variables to include: 'cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight'
    id_vars = ['cardio']
    value_vars = ['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight']
    df_cat = pd.melt(df_cat, id_vars=id_vars, value_vars=value_vars, 
                     var_name='variable', value_name='value')
    
    # Create the categorical plot
    fig = sns.catplot(data=df_cat, x='variable', y='value', hue='cardio', kind='bar',
                      col='variable', col_wrap=3, height=4, aspect=1.3)
    
    fig.set_axis_labels('variable', 'value')
    fig.set_titles('{col_name}')
    
    # Save the figure
    fig.savefig('catplot.png')
    return fig

# Draw Heat Map
def draw_heat_map():
    # Clean the data in the df_heat variable
    df_heat = df.copy()
    
    # Remove data points that have incorrect values
    # systolic blood pressure (ap_hi) is higher than diastolic (ap_lo)
    df_heat = df_heat[(df_heat['ap_hi'] <= df_heat['ap_lo'])]
    
    # Cholesterol is 0 (only acceptable value, meaning the person is healthy)
    df_heat = df_heat[(df_heat['cholesterol'] != 0)]
    
    # Glucose is 0 (only acceptable value)
    df_heat = df_heat[(df_heat['gluc'] != 0)]
    
    # Height is less than the 2.5th percentile
    df_heat = df_heat[(df_heat['height'] >= df_heat['height'].quantile(0.025))]
    
    # Height is more than the 97.5th percentile
    df_heat = df_heat[(df_heat['height'] <= df_heat['height'].quantile(0.975))]
    
    # Weight is less than the 2.5th percentile
    df_heat = df_heat[(df_heat['weight'] >= df_heat['weight'].quantile(0.025))]
    
    # Weight is more than the 97.5th percentile
    df_heat = df_heat[(df_heat['weight'] <= df_heat['weight'].quantile(0.975))]
    
    # Calculate the correlation matrix
    corr = df_heat.corr()
    
    # Generate a mask for the upper triangle
    mask = np.triu(np.ones_like(corr, dtype=bool))
    
    # Set up the matplotlib figure
    fig, ax = plt.subplots(figsize=(10, 8))
    
    # Draw the heatmap
    sns.heatmap(corr, mask=mask, annot=True, fmt='.1f', cmap='coolwarm', 
                center=0, square=True, linewidths=1, cbar_kws={"shrink": 0.8})
    
    # Save the figure
    fig.savefig('heatmap.png')
    return fig

# Call the functions to generate the plots
if __name__ == '__main__':
    draw_cat_plot()
    draw_heat_map()
