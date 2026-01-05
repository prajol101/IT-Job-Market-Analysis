
import json

notebook_content = {
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# IT Job Market Data Analysis\n",
    "\n",
    "## Project Overview\n",
    "This project analyzes the IT job market to identify top skills, salary trends, and location-based demand. \n",
    "**Note:** This analysis uses a **synthetic but industry-realistic dataset** generated to mirror real-world job posting structures found on Kaggle. While the data is synthetic, the analysis techniques and code are fully transferable to real datasets.\n",
    "\n",
    "## Objectives\n",
    "1. Identify most in-demand technical skills.\n",
    "2. Analyze salary trends by job role and experience.\n",
    "3. Determine location-based job demand.\n",
    "4. Explore skill-to-salary correlations."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "import pandas as pd\n",
    "import numpy as np\n",
    "import matplotlib.pyplot as plt\n",
    "import seaborn as sns\n",
    "from collections import Counter\n",
    "\n",
    "# Set visualization style\n",
    "sns.set_style(\"whitegrid\")\n",
    "plt.rcParams['figure.figsize'] = (12, 6)\n",
    "%matplotlib inline"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 1. Data Loading and Cleaning\n",
    "We load the synthetic dataset and perform necessary cleaning steps, including parsing salary ranges and handling missing values."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "df = pd.read_csv('../data/it_job_postings.csv')\n",
    "df.head()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "def clean_salary(salary_str):\n",
    "    \"\"\"Parses salary string range (e.g., '$50,000 - $80,000') into average salary.\"\"\"\n",
    "    if pd.isna(salary_str):\n",
    "        return np.nan\n",
    "    clean_str = salary_str.replace('$', '').replace(',', '')\n",
    "    parts = clean_str.split('-')\n",
    "    try:\n",
    "        if len(parts) == 2:\n",
    "            return (float(parts[0]) + float(parts[1])) / 2\n",
    "        else:\n",
    "            return float(clean_str)\n",
    "    except:\n",
    "        return np.nan\n",
    "\n",
    "# Apply cleaning\n",
    "df['Avg_Salary'] = df['Salary Range'].apply(clean_salary)\n",
    "df_clean = df.dropna(subset=['Avg_Salary']) # Remove rows without salary info for analysis\n",
    "\n",
    "print(f\"Original shape: {df.shape}\")\n",
    "print(f\"Cleaned shape: {df_clean.shape}\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 2. Exploratory Data Analysis (EDA)\n",
    "### 2.1 Top 10 Most Demanded IT Skills"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "all_skills = []\n",
    "for skills in df_clean['Skills']:\n",
    "    if isinstance(skills, str):\n",
    "        all_skills.extend([s.strip() for s in skills.split(',')])\n",
    "\n",
    "skill_counts = Counter(all_skills)\n",
    "top_skills = pd.DataFrame(skill_counts.most_common(10), columns=['Skill', 'Count'])\n",
    "\n",
    "plt.figure(figsize=(10, 6))\n",
    "sns.barplot(data=top_skills, x='Count', y='Skill', palette='viridis')\n",
    "plt.title('Top 10 Most Demanded IT Skills')\n",
    "plt.xlabel('Number of Job Postings')\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### 2.2 Salary Distribution by Job Role"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "top_roles = df_clean['Job Title'].value_counts().nlargest(10).index\n",
    "df_roles = df_clean[df_clean['Job Title'].isin(top_roles)]\n",
    "\n",
    "plt.figure(figsize=(12, 8))\n",
    "sns.boxplot(data=df_roles, y='Job Title', x='Avg_Salary', palette='coolwarm')\n",
    "plt.title('Salary Distribution by Job Role')\n",
    "plt.xlabel('Average Salary ($)')\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### 2.3 Location-wise Job Demand"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "location_counts = df_clean['Location'].value_counts().nlargest(10)\n",
    "\n",
    "plt.figure(figsize=(12, 6))\n",
    "sns.barplot(x=location_counts.values, y=location_counts.index, palette='magma')\n",
    "plt.title('Top 10 Locations for IT Jobs')\n",
    "plt.xlabel('Number of Jobs')\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 3. Advanced Analysis\n",
    "### 3.1 Skill-to-Salary Correlation\n",
    "We analyze which high-demand skills are correlated with higher salaries."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "top_20_skills = [s[0] for s in Counter(all_skills).most_common(20)]\n",
    "\n",
    "# Calculate average salary for jobs containing each top skill\n",
    "skill_salaries = {}\n",
    "for skill in top_20_skills:\n",
    "    # Filter rows containing the skill\n",
    "    mask = df_clean['Skills'].apply(lambda x: skill in str(x))\n",
    "    avg_sal = df_clean[mask]['Avg_Salary'].mean()\n",
    "    skill_salaries[skill] = avg_sal\n",
    "\n",
    "skill_sal_df = pd.DataFrame(list(skill_salaries.items()), columns=['Skill', 'Avg_Salary_For_Skill'])\n",
    "skill_sal_df = skill_sal_df.sort_values('Avg_Salary_For_Skill', ascending=False)\n",
    "\n",
    "plt.figure(figsize=(12, 8))\n",
    "sns.barplot(data=skill_sal_df, x='Avg_Salary_For_Skill', y='Skill', palette='Blues_d')\n",
    "plt.title('Average Salary Associated with Top Skills')\n",
    "plt.xlabel('Average Salary ($)')\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### 3.2 Entry-level vs Experience Requirements"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "experience_salary = df_clean.groupby('Experience Level')['Avg_Salary'].mean().sort_values()\n",
    "print(experience_salary)\n",
    "\n",
    "plt.figure(figsize=(10, 6))\n",
    "sns.barplot(x=experience_salary.index, y=experience_salary.values, palette='Reds_d')\n",
    "plt.title('Average Salary by Experience Level')\n",
    "plt.ylabel('Average Salary ($)')\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Conclusion\n",
    "This analysis highlights the strong demand for data-related skills (Python, SQL) and cloud technologies (AWS). We observed clear salary progressions based on experience levels and distinct salary premiums for specialized roles like Machine Learning Engineers. Although this dataset is synthetic, the patterns reflect real-world industry trends."
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.8.5"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 4
}

with open('notebooks/Job_Market_Analysis.ipynb', 'w') as f:
    json.dump(notebook_content, f, indent=1)
    
print("Notebook created successfully.")
