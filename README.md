# Salon Experiment & Causal Analysis

### Measuring the True Impact of Business Changes Using A/B Testing and Causal Inference

## 1. Project Overview

This project focuses on evaluating the impact of business changes in a fictional salon and spa chain operating across 22 outlets in Coimbatore, India.

The objective is to distinguish genuine business improvements from seasonal changes and other external factors using statistical analysis and causal inference techniques.

The project demonstrates how appointment, customer, service and revenue data can be used to design experiments, measure treatment effects and support data-driven business decisions.

**Project Type:** Data Analytics | A/B Testing | Causal Inference  
**Tools:** Python, Google Colab  
**Dataset:** Synthetic demonstration data

## 2. Project Objectives

- Design a statistically valid A/B testing experiment.
- Define hypotheses, primary metrics and guardrail metrics.
- Calculate sample size and experiment duration using statistical power analysis.
- Clean and prepare appointment and customer data.
- Check randomisation balance and Sample Ratio Mismatch (SRM).
- Estimate treatment effects using statistical tests and confidence intervals.
- Evaluate historical business changes using Difference-in-Differences.
- Check the parallel-trends assumption.
- Analyse treatment effects across customer segments.
- Apply CUPED or regression adjustment to investigate variance reduction.
- Provide a business recommendation: Go, No-Go or Extend.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| SciPy | Statistical testing |
| Statsmodels | Regression and causal analysis |
| Matplotlib | Data visualisation |
| Seaborn | Statistical visualisation |
| Google Colab | Notebook execution |

## 4. Statistical Methods

The project covers the following methods:

1. A/B Testing
2. Hypothesis Testing
3. Statistical Power Analysis
4. Sample Size Calculation
5. Randomisation Balance Checks
6. Sample Ratio Mismatch Detection
7. Welch's T-Test
8. Bootstrap Confidence Intervals
9. Difference-in-Differences (DiD)
10. Parallel-Trends Assessment
11. Customer Segment Analysis
12. CUPED and Regression Adjustment

## 5. Project Structure

```text
Salon-Experiment-Causal-Analysis/
│
├── data/
│   ├── experiment_appointments.csv
│   └── historical_region_month.csv
│
├── Experiment_Design_Document.docx
├── One_Page_Decision_Memo.docx
├── salon_experiment_analysis.ipynb
├── generate_data.py
├── requirements.txt
├── README.md
└── SUBMISSION_CHECKLIST.md
```

## 6. Dataset Information

The repository includes two synthetic datasets:

**experiment_appointments.csv**
- Appointment records
- Customer identifiers
- Outlet and service information
- Treatment assignment
- Appointment status
- Revenue information

**historical_region_month.csv**
- Monthly regional records
- Treated and control regions
- Historical business performance
- Pre-intervention and post-intervention periods

**Important:** These datasets are synthetically generated for project demonstration and educational analysis. They are not actual business records from a real salon chain.

## 7. How to Run the Project

### Option 1: Google Colab

1. Open Google Colab: https://colab.research.google.com/
2. Select the GitHub option.
3. Enter this repository URL:

   https://github.com/siddhikshaik/Salon-Experiment-Causal-Analysis

4. Open `salon_experiment_analysis.ipynb`.
5. Upload the two CSV datasets if prompted.
6. Run the notebook cells in sequence.

### Option 2: Run Locally

Clone the repository:

```bash
git clone https://github.com/siddhikshaik/Salon-Experiment-Causal-Analysis.git
```

Navigate to the project folder and install dependencies:

```bash
pip install -r requirements.txt
```

Run the notebook:

```bash
jupyter notebook salon_experiment_analysis.ipynb
```

## 8. Project Deliverables

| Deliverable | File |
|---|---|
| Experiment Design | Experiment_Design_Document.docx |
| Statistical Analysis | salon_experiment_analysis.ipynb |
| Business Recommendation | One_Page_Decision_Memo.docx |
| Supporting Data | data/ |
| Data Generation Script | generate_data.py |

## 9. Expected Learning Outcomes

- Understanding experimental design and A/B testing.
- Applying statistical techniques to business problems.
- Evaluating causal relationships.
- Understanding confounding factors and seasonal effects.
- Measuring uncertainty using confidence intervals.
- Communicating statistical findings through business recommendations.

## 10. Limitations

The project uses synthetic demonstration data. Results should not be interpreted as verified findings about an actual salon business.

Causal conclusions depend on the validity of randomisation, measurement quality, model assumptions and the parallel-trends assumption for Difference-in-Differences.

## 11. Author

**Siddhik Shaik**

B.Tech – Computer Science and Engineering

### GitHub Repository

https://github.com/siddhikshaik/Salon-Experiment-Causal-Analysis

---

*This project was developed as a practical demonstration of A/B testing, statistical analysis and causal inference for business decision-making.*
