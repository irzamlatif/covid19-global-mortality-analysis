import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.ticker as ticker



df = pd.read_csv('COVID DEATHS.csv')

#  Cleaning the data
df_clean = df.dropna(subset=['continent'])
df_clean['date'] = pd.to_datetime(df_clean['date'])


# Global cumulative deaths
global_deaths = df_clean.groupby('date')['total_deaths'].sum()

# Total deaths by continent
continent_deaths = df_clean.groupby('continent')['total_deaths'].max()

# Daily deaths for boxplot
daily_deaths = df_clean[['continent', 'new_deaths']].dropna()
filtered_daily_deaths = daily_deaths[daily_deaths['new_deaths'] > 0]

# Prepare for pie chart
continent_total_deaths = df_clean.groupby('continent')['total_deaths'].max()

#  Createing summary table
summary_table = df_clean.groupby('continent').agg(
    mean_daily_deaths=('new_deaths', 'mean'),
    max_daily_deaths=('new_deaths', 'max'),
    median_daily_deaths=('new_deaths', 'median')
).round(2)

summary_table.to_csv('summary_table.csv')

# --- Plot 1: line plot total deaths globally for checking the trends ---
plt.figure(figsize=(10,6))
plt.plot(global_deaths.index, global_deaths.values)
plt.title('Global Cumulative COVID-19 Deaths Over Time')
plt.xlabel('Date')
plt.ylabel('Total Deaths')
plt.grid(True)
plt.gca().yaxis.set_major_formatter(ticker.StrMethodFormatter('{x:,.0f}'))
plt.tight_layout()
plt.savefig('plot1ass.png')
plt.show()
plt.close()

# --- Plot 2: bar plot with respect to total deaths in differnt continents exact numbers ---
plt.figure(figsize=(8,6))
sns.barplot(x=continent_deaths.index, y=continent_deaths.values)
plt.title('Total COVID-19 Deaths by Continent')
plt.xlabel('Continent')
plt.ylabel('Total Deaths')
plt.xticks(rotation=45)
plt.gca().yaxis.set_major_formatter(ticker.StrMethodFormatter('{x:,.0f}'))
plt.tight_layout()
plt.savefig('plot2ass.png')
plt.show()
plt.close()

# --- Plot 3: boxplots for distribution across differnt continents for daily new deaths ---
plt.figure(figsize=(10,6))
sns.boxplot(x='continent', y='new_deaths', data=filtered_daily_deaths)
plt.title('Distribution of Daily New COVID-19 Deaths by Continent')
plt.xlabel('Continent')
plt.ylabel('Daily New Deaths')
plt.ylim(0, 2000)  # Focus on reasonable range
plt.tight_layout()
plt.savefig('plot3ass')
plt.show()
plt.close()

# --- Plot 4: pie chart for total deaths counts globally ---
plt.figure(figsize=(8,8))
plt.pie(continent_total_deaths.values, labels=continent_total_deaths.index, autopct='%1.1f%%', startangle=140)
plt.title('Proportion of Total COVID-19 Deaths by Continent')
plt.tight_layout()
plt.savefig('plot4ass')
plt.show()
plt.close()


fig, ax = plt.subplots(figsize=(8, 4))
ax.xaxis.set_visible(False)
ax.yaxis.set_visible(False)
ax.axis('off')

table = plt.table(
    cellText=summary_table.reset_index().values,
    colLabels=summary_table.reset_index().columns,
    cellLoc='center',
    loc='center'
)

table.auto_set_font_size(False)
table.set_fontsize(10)
table.scale(1.2, 1.2)

plt.tight_layout()
plt.savefig('summary_table_image.png')
plt.show()
plt.close()