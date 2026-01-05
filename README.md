
# Python Job Market Data Analysis

## 📌 Project Overview
This project analyzes the current state of the IT job market using Python. It explores demand for various technical skills, salary trends across different roles and experience levels, and location-based job opportunities. 

**Note on Dataset:**
This project utilizes a **synthetic but industry-realistic dataset** designed to mirror the structure of real-world job posting data (e.g., from Kaggle). While the data is generated for demonstration purposes, the analysis methodology, code structure, and visualization techniques are fully applicable to real-world datasets.

## 🔍 Key Findings
- **Top Skills:** Python, SQL, and AWS are consistently among the most demanded skills across all IT roles.
- **Salary Trends:** Specialized roles like Machine Learning Engineers and Data Scientists command a premium over generalist development roles. Statistical analysis confirms a significant salary progression from Entry-level to Senior positions.
- **Location:** Major tech hubs (e.g., San Francisco, New York) show the highest job volume and salary ranges.
- **Skill Premiums:** Proficiency in cloud technologies (AWS, Docker) and data tools (Pandas, NumPy) is correlated with higher average salaries.

## 🛠️ Tools & Technologies Used
- **Language:** Python 3
- **Libraries:**
  - **Pandas:** Data manipulation and cleaning.
  - **NumPy:** Numerical operations.
  - **Matplotlib & Seaborn:** Data visualization.
  - **Jupyter Notebook:** Interactive environment for analysis.

## 🚀 How to Run
1. Clone the repository:
   ```bash
   git clone <repository_url>
   cd Job-market-data-analysis
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Generate the dataset (Optional):
   ```bash
   python src/generate_data.py
   ```
4. Run the analysis script (to generate images):
   ```bash
   python src/analysis.py
   ```
5. Open the analysis notebook:
   ```bash
   jupyter notebook notebooks/Job_Market_Analysis.ipynb
   ```

## ⚠️ Limitations
- **Synthetic Data:** The dataset is generated based on probabilistic rules and does not reflect real-time market fluctuations.
- **Simplified Salary Parsing:** The salary cleaning logic assumes a specific string format; real-world data often requires more complex regex patterns to handle hourly rates, annual ranges, and non-standard text.
- **Scope:** The analysis focuses on a snapshot of time and does not account for temporal trends (e.g., year-over-year growth).

## 🔮 Future Work
- Integrate real-time data scraping from job portals.
- Implement Natural Language Processing (NLP) to extract skills from unstructured job descriptions.
- Add clustering algorithms (e.g., K-Means) to group similar job roles based on skill sets.
