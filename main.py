import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# Generate synthetic data
np.random.seed(42)
data = {
    'Year': np.random.randint(1960, 2024, 50),
    'Genre': np.random.choice(['Rock', 'Pop', 'Hip Hop', 'Electronic', 'Jazz'], 50),
    'Danceability': np.random.rand(50),
    'Energy': np.random.rand(50),
    'Acousticness': np.random.rand(50)
}
df = pd.DataFrame(data)


#Error Handling for missing or inappropriate data
if df.isnull().values.any():
    raise ValueError("The DataFrame contains missing values. Please handle them before proceeding.")
if not all(df['Year'].apply(lambda x: isinstance(x, int))):
    raise ValueError("The 'Year' column must contain only integer values.")
if not all(df['Genre'].apply(lambda x: isinstance(x, str))):
    raise ValueError("The 'Genre' column must contain only string values.")
if not all(df[['Danceability', 'Energy', 'Acousticness']].applymap(lambda x: isinstance(x, (int, float)))):
    raise ValueError("The 'Danceability', 'Energy', and 'Acousticness' columns must contain only numeric values.")


#Data Visualization
plt.figure(figsize=(12, 6))
sns.lineplot(x='Year', y='Danceability', hue='Genre', data=df, marker='o', ci=None)
plt.title('Danceability of Music Genres Over Time')
plt.xlabel('Year')
plt.ylabel('Danceability')
plt.show()

plt.figure(figsize=(12, 6))
sns.scatterplot(x='Energy', y='Acousticness', hue='Genre', data=df, size='Year', sizes=(20, 200))
plt.title('Energy vs. Acousticness by Genre')
plt.xlabel('Energy')
plt.ylabel('Acousticness')
plt.show()


#Further analysis and visualization can be added here, such as:
# - FacetGrid for multiple genre comparisons
# - Pairplot for correlation analysis
# - Regression plots to show trends