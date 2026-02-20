# The Elite Wellness: Luxury Real Estate Amenity Analytics
> **Leveraging Business Analytics to Transform Underutilized "Dead Space" into Revenue-Generating Assets.**

## 🌟 Overview & Story
In the high-density luxury real estate market (such as Boston, MA), "dead space"—unused basements, storage areas, or inefficient common rooms—is a liability for landlords. This project analyzes tenant survey data for **The Elite Wellness**, a startup concept that turns these areas into premium, fully functional gyms.

By following the **CRISP-DM framework**, I have developed a data-driven strategy to help landlords increase rent premiums and optimize building utility.

### 🎯 Strategic Business Questions
1. **Acquisition:** Which buildings should be targeted based on unused square footage and demand?
2. **Revenue:** Which resident demographics are willing to pay the highest rent premium?
3. **Product:** Which features (Personal Training vs. Group Classes) drive the highest engagement?

---

## 🛠️ Technical Stack & Methodology
* **Language:** Python 3.13
* **Libraries:** `Pandas`, `NumPy`, `Scikit-Learn`, `Seaborn`, `Matplotlib`.
* **Framework:** **CRISP-DM** (Cross-Industry Standard Process for Data Mining).
* **Project Management:** Applied 5+ years of PM experience to ensure data alignment with stakeholder (landlord) goals.



---

## 🧹 Data Preparation & Cleaning
Real-world survey data is notoriously "noisy." I implemented a robust cleaning pipeline to ensure data integrity:
* **Header Reconstruction:** Repaired character encoding issues and "exploded" headers (e.g., converting `_a_g_e_` into `age`).
* **Imputation:** Addressed missing values in age and engagement metrics using **Median Imputation** to prevent outliers from skewing the strategy.
* **Feature Engineering:** Developed a `pt_binary` indicator to isolate the impact of Personal Training on resident loyalty.

---

## 📊 Key Insights (EDA)
* **Engagement Drivers:** Analysis revealed that "Premium" subscribers exhibit significantly higher "stickiness" and visit frequency than "Standard" members.
* **The "Power User" Profile:** Data visualizations identified a core demographic (Ages 25–40) as the primary target for rent upsells.
* **Amenity Impact:** Findings suggest that facility comfort is a stronger predictor of usage than age alone.



---

## 🤖 Modeling & Evaluation (Regression)
* **Framework:** Linear Regression.
* **Target Variable:** `visit_per_week` (A proxy for resident engagement and perceived value).
* **Outcome:** Developed a predictive model to estimate usage frequency, providing landlords with a quantitative "Success Metric" to justify capital expenditures before construction begins.

---

## 📈 Visualizations
![Engagement vs Age](age_engagement.png)
![Weekly Subscription Usage](usage_by_tier.png)

---

## 🚀 Getting Started
To replicate this analysis:
1. Clone the repository: `git clone https://github.com/YOUR_USERNAME/The-Elite-Wellness-Analytics.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the analysis: `python scripts/Elite_Wellness_Analysis.py`

---
## 👤 About the Author
**Sakshi Shah** * **Candidate:** MS in Business Analytics, Suffolk University (Expected May 2026)
* **Experience:** 5+ years as a Business Analyst (Capgemini, SEED Suffolk Clinic)
* **Specialization:** Enterprise Data Management, Data Governance, and Business Analytics.
* **Location:** Boston, MA

[LinkedIn Profile](www.linkedin.com/in/sakshi-shah-4599a4145)
