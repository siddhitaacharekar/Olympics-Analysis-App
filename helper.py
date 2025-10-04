import numpy as np
import pandas as pd


def fetch_medal_tally(df, year, country):
    medal_df = df.drop_duplicates(subset=['Team', 'NOC', 'Games', 'Year', 'City', 'Sport', 'Event', 'Medal'])

    # Filter based on year and country
    if year == 'Overall' and country == 'Overall':
        temp_df = medal_df
        group_by_col = 'region'
    elif year == 'Overall':
        temp_df = medal_df[medal_df['region'] == country]
        group_by_col = 'Year'
    elif country == 'Overall':
        temp_df = medal_df[medal_df['Year'] == int(year)]
        group_by_col = 'region'
    else:
        temp_df = medal_df[(medal_df['Year'] == int(year)) & (medal_df['region'] == country)]
        group_by_col = 'region'

    # Remove rows with no medals
    temp_df = temp_df.dropna(subset=['Medal'])

    # Count medals by type
    medal_count = temp_df.groupby([group_by_col, 'Medal']).size().unstack(fill_value=0).reset_index()

    # Ensure all medal columns exist
    for medal in ['Gold', 'Silver', 'Bronze']:
        if medal not in medal_count.columns:
            medal_count[medal] = 0

    # Calculate total
    medal_count['Total'] = medal_count['Gold'] + medal_count['Silver'] + medal_count['Bronze']

    # Sort by gold medals
    medal_count = medal_count.sort_values(by='Gold', ascending=False).reset_index(drop=True)

    # Select and order columns
    columns = [group_by_col, 'Gold', 'Silver', 'Bronze', 'Total']
    medal_count = medal_count[[col for col in columns if col in medal_count.columns]]

    return medal_count


def country_year_list(df):
    years = df['Year'].dropna().unique().tolist()
    years = sorted([int(y) for y in years])
    years.insert(0, 'Overall')

    countries = df['region'].dropna().unique().tolist()
    countries.sort()
    countries.insert(0, 'Overall')

    return years, countries


def data_over_time(df, col):
    data = df.drop_duplicates(subset=['Year', col])['Year'].value_counts().reset_index()
    data.columns = ['Edition', col]
    data = data.sort_values('Edition')
    return data


def most_successful(df, sport):
    temp_df = df.dropna(subset=['Medal'])

    if sport != 'Overall':
        temp_df = temp_df[temp_df['Sport'] == sport]

    if temp_df.empty:
        return pd.DataFrame(columns=['Name', 'Medals', 'Sport', 'region'])

    success = temp_df['Name'].value_counts().reset_index()
    success.columns = ['Name', 'Medals']

    # Get unique athlete info
    athlete_info = df[['Name', 'Sport', 'region']].drop_duplicates('Name')
    merged = success.merge(athlete_info, on='Name', how='left')
    merged = merged.head(15)

    return merged[['Name', 'Medals', 'Sport', 'region']]


def yearwise_medal_tally(df, country):
    temp_df = df.dropna(subset=['Medal'])
    temp_df = temp_df.drop_duplicates(subset=['Team', 'NOC', 'Games', 'Year', 'City', 'Sport', 'Event', 'Medal'])

    country_df = temp_df[temp_df['region'] == country]

    if country_df.empty:
        return pd.DataFrame(columns=['Year', 'Medal'])

    medal_tally = country_df.groupby('Year').size().reset_index()
    medal_tally.columns = ['Year', 'Medal']

    return medal_tally


def country_event_heatmap(df, country):
    temp_df = df.dropna(subset=['Medal'])
    temp_df = temp_df.drop_duplicates(subset=['Team', 'NOC', 'Games', 'Year', 'City', 'Sport', 'Event', 'Medal'])

    country_df = temp_df[temp_df['region'] == country]

    if country_df.empty:
        return pd.DataFrame()

    heatmap_df = country_df.pivot_table(index='Sport', columns='Year', values='Medal', aggfunc='count').fillna(0)
    return heatmap_df


def most_successful_countrywise(df, country):
    temp_df = df.dropna(subset=['Medal'])
    temp_df = temp_df[temp_df['region'] == country]

    if temp_df.empty:
        return pd.DataFrame(columns=['Name', 'Medals', 'Sport'])

    top_athletes = temp_df['Name'].value_counts().reset_index()
    top_athletes.columns = ['Name', 'Medals']

    # Get unique athlete info
    athlete_info = df[df['region'] == country][['Name', 'Sport']].drop_duplicates('Name')
    merged = top_athletes.merge(athlete_info, on='Name', how='left')
    merged = merged.head(10)

    return merged[['Name', 'Medals', 'Sport']]


def weight_v_height(df, sport):
    athlete_df = df.drop_duplicates(subset=['Name', 'region'])
    athlete_df['Medal'] = athlete_df['Medal'].fillna('No Medal')

    if sport != 'Overall':
        return athlete_df[athlete_df['Sport'] == sport]
    return athlete_df


def men_vs_women(df):
    athlete_df = df.drop_duplicates(subset=['Name', 'region'])

    men = athlete_df[athlete_df['Sex'] == 'M'].groupby('Year').size().reset_index()
    women = athlete_df[athlete_df['Sex'] == 'F'].groupby('Year').size().reset_index()

    men.columns = ['Year', 'Male']
    women.columns = ['Year', 'Female']

    final_df = pd.merge(men, women, on='Year', how='outer')
    final_df = final_df.fillna(0).sort_values('Year')

    final_df['Male'] = final_df['Male'].astype(int)
    final_df['Female'] = final_df['Female'].astype(int)

    return final_df