
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import re
from collections import Counter

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

def load_data(filepath="data/it_job_postings.csv"):
    df = pd.read_csv(filepath)
    print(f"Data Loaded: {df.shape}")
    return df

def clean_salary(salary_str):
    """Parses salary string range into average salary."""
    if pd.isna(salary_str):
        return np.nan
    # Remove '$' and ','
    clean_str = salary_str.replace('$', '').replace(',', '')
    parts = clean_str.split('-')
    try:
        if len(parts) == 2:
            min_sal = float(parts[0])
            max_sal = float(parts[1])
            return (min_sal + max_sal) / 2
        else:
            return float(clean_str)
    except:
        return np.nan

def clean_data(df):
    # 1. Drop duplicates
    df = df.drop_duplicates()
    
    # 2. Parse Salary
    df['Avg_Salary'] = df['Salary Range'].apply(clean_salary)
    df = df.dropna(subset=['Avg_Salary']) # For this analysis, we stick to rows with salary
    
    # 3. Standardize Experience
    # Already standard from generation, but good to have mapping code for realism
    
    print(f"Data Cleaned: {df.shape}")
    return df

def perform_eda(df):
    # 1. Top 10 Skills
    all_skills = []
    for skills in df['Skills']:
        if isinstance(skills, str):
            all_skills.extend([s.strip() for s in skills.split(',')])
    
    skill_counts = Counter(all_skills)
    top_skills = pd.DataFrame(skill_counts.most_common(10), columns=['Skill', 'Count'])
    
    plt.figure(figsize=(10, 6))
    sns.barplot(data=top_skills, x='Count', y='Skill', palette='viridis')
    plt.title('Top 10 Most Demanded IT Skills')
    plt.savefig('images/eda_top_skills.png')
    plt.close()
    
    # 2. Salary by Job Role
    plt.figure(figsize=(12, 8))
    # Filter for top 10 most common roles to keep chart readable
    top_roles = df['Job Title'].value_counts().nlargest(10).index
    df_filtered = df[df['Job Title'].isin(top_roles)]
    
    sns.boxplot(data=df_filtered, y='Job Title', x='Avg_Salary', palette='coolwarm')
    plt.title('Salary Distribution by Job Role')
    plt.savefig('images/eda_salary_roles.png')
    plt.close()
    
    # 3. Location Demand
    location_counts = df['Location'].value_counts().nlargest(10)
    plt.figure(figsize=(12, 6))
    sns.barplot(x=location_counts.values, y=location_counts.index, palette='magma')
    plt.title('Top 10 Locations for IT Jobs')
    plt.savefig('images/eda_locations.png')
    plt.close()

def advanced_analysis(df):
    # Skill-Salary Correlation for Top Skills
    all_skills = []
    for skills in df['Skills']:
        if isinstance(skills, str):
            all_skills.extend([s.strip() for s in skills.split(',')])
    top_20_skills = [s[0] for s in Counter(all_skills).most_common(20)]
    
    # Create binary columns for top skills
    skill_data = df.copy()
    for skill in top_20_skills:
        skill_data[skill] = skill_data['Skills'].apply(lambda x: 1 if skill in str(x) else 0)
        
    # Calculate average salary for each skill
    skill_salaries = {}
    for skill in top_20_skills:
        avg_sal = skill_data[skill_data[skill] == 1]['Avg_Salary'].mean()
        skill_salaries[skill] = avg_sal
        
    skill_sal_df = pd.DataFrame(list(skill_salaries.items()), columns=['Skill', 'Avg_Salary_For_Skill'])
    skill_sal_df = skill_sal_df.sort_values('Avg_Salary_For_Skill', ascending=False)
    
    plt.figure(figsize=(12, 8))
    sns.barplot(data=skill_sal_df, x='Avg_Salary_For_Skill', y='Skill', palette='Blues_d')
    plt.title('Average Salary Associated with Top Skills')
    plt.xlabel('Average Salary ($)')
    plt.savefig('images/advanced_skill_salary.png')
    plt.close()
    
    # Entry vs Senior Analysis
    experience_salary = df.groupby('Experience Level')['Avg_Salary'].mean().sort_values()
    print("\nAverage Salary by Experience Level:")
    print(experience_salary)

if __name__ == "__main__":
    print("Starting Analysis...")
    df = load_data()
    df = clean_data(df)
    perform_eda(df)
    advanced_analysis(df)
    print("Analysis Complete. Images saved.")
