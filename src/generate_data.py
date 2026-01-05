
import pandas as pd
import numpy as np
import random

def generate_synthetic_data(num_rows=1500):
    """
    Generates a synthetic IT job postings dataset mirroring common Kaggle datasets.
    Columns: Job Title, Skills, Salary Range, Location, Experience Level, Company.
    """
    
    # Define distinct categories for realism
    job_titles = [
        'Data Scientist', 'Data Analyst', 'Software Engineer', 'Machine Learning Engineer',
        'Python Developer', 'DevOps Engineer', 'Backend Developer', 'Frontend Developer',
        'Full Stack Developer', 'AI Researcher', 'Business Intelligence Analyst'
    ]
    
    locations = [
        'New York, NY', 'San Francisco, CA', 'Austin, TX', 'Seattle, WA', 'Remote',
        'Boston, MA', 'Chicago, IL', 'Los Angeles, CA', 'Denver, CO', 'Bangalore, India',
        'London, UK', 'Toronto, Canada', 'Berlin, Germany'
    ]
    
    companies = [
        'Tech Solutions Inc.', 'DataCorp', 'InnovateX', 'CloudSystems', 'AlphaTech',
        'FutureNet', 'SoftServe', 'Global IT', 'StartupHub', 'Enterprise Logic'
    ]
    
    experience_levels = ['Entry Level', 'Mid Level', 'Senior Level', 'Executive', 'Intern']
    
    # Skills mapping to ensure logical combinations (though we'll add some noise)
    skills_pool = [
        'Python', 'SQL', 'AWS', 'Java', 'React', 'Docker', 'Kubernetes', 'Machine Learning',
        'Pandas', 'NumPy', 'TensorFlow', 'PyTorch', 'Excel', 'Tableau', 'Power BI',
        'C++', 'NoSQL', 'Linux', 'Git', 'Azure', 'GCP', 'JavaScript', 'HTML/CSS'
    ]
    
    data = []
    
    for _ in range(num_rows):
        job = random.choice(job_titles)
        loc = random.choice(locations)
        exp = random.choice(experience_levels)
        company = random.choice(companies)
        
        # Skill generation based on role (probabilistic)
        job_skills = []
        num_skills = random.randint(3, 8)
        
        if 'Data' in job or 'Research' in job:
            relevant_skills = ['Python', 'SQL', 'Pandas', 'NumPy', 'Machine Learning', 'Tableau', 'Excel']
        elif 'Developer' in job or 'Engineer' in job:
            relevant_skills = ['Java', 'React', 'JavaScript', 'AWS', 'Docker', 'Git', 'Linux', 'C++']
        else:
            relevant_skills = skills_pool
            
        # Mix relevant skills with some random ones for variety
        job_skills.extend(random.sample(relevant_skills, min(len(relevant_skills), random.randint(2, 5))))
        remaining_pool = list(set(skills_pool) - set(job_skills))
        if remaining_pool:
            job_skills.extend(random.sample(remaining_pool, random.randint(1, 3)))
            
        skills_str = ", ".join(job_skills)
        
        # Salary logic
        base_salary = 50000
        if 'Senior' in exp: base_salary += 60000
        elif 'Mid' in exp: base_salary += 30000
        elif 'Executive' in exp: base_salary += 100000
        
        if 'Data Scientist' in job or 'Machine Learning' in job: base_salary += 20000
        if loc in ['New York, NY', 'San Francisco, CA']: base_salary += 20000
        if loc == 'Bangalore, India': base_salary = base_salary * 0.4 # Localize roughly
        
        # Random noise
        min_sal = int(base_salary * random.uniform(0.9, 1.1))
        max_sal = int(min_sal * random.uniform(1.2, 1.5))
        
        # Format Salary Range (mix of formats for data cleaning challenge)
        if random.random() > 0.1:
            salary_range = f"${min_sal:,} - ${max_sal:,}"
        else:
            salary_range = np.nan # Missing value simulation
            
        data.append([job, skills_str, salary_range, loc, exp, company])
        
    df = pd.DataFrame(data, columns=['Job Title', 'Skills', 'Salary Range', 'Location', 'Experience Level', 'Company'])
    return df

if __name__ == "__main__":
    print("Generating synthetic dataset...")
    df = generate_synthetic_data()
    # Introduce some duplicates
    df = pd.concat([df, df.sample(50)], ignore_index=True)
    output_path = "data/it_job_postings.csv"
    df.to_csv(output_path, index=False)
    print(f"Dataset generated at: {output_path}")
    print(df.head())
    print(df.info())
