# Provincial Risk Classifier
The project aims to classify provinces that are likely exposed and vulnerable to floods using biweekly insights on flood events. 


## Dataset source
**PH flood events (2024-2026)**
https://data.humdata.org/dataset/fao-eve-global-flood-monitoring-system/resource/834230fc-d1ee-4bfe-93a7-3da0e9453384

**Annual GDP**
https://psa.gov.ph/statistics/ppa/tables

**Annual LDRRMF**
https://blgf.gov.ph/lgu-timeseries-data/

**Population**
https://psa.gov.ph/content/2024-census-population-popcen-population-counts-declared-official-president


## Environment setup
### Prerequisites
Ensure that the following are installed on your machine:
Python 3.15+ | https://www.python.org/downloads/
Git | https://git-scm.com/install/

### Installation
1. **Clone the repository:**
  ```bash
  git clone https://github.com/gaberoun/provincial_risk_classifier.git
  cd provincial_risk_classifier
  ```
2. **Install dependencies:**
  ```bash
  python -m venv sklearn-env
  source sklearn-env/bin/activate

  pip install -U scikit-learn pandas matplotlib jupyterlab seaborn mlxtend
  ```


## Training and Evaluation Replication
- **Notebook**
1. Navigate to notebooks/dt_model.ipynb
2. Select kernel: sklearn-env
3. 'Run All'
   
- **Terminal**
  ```bash
  cd models
  python dt_model.py
  ```


## Expected Results
**F1-scores**
| --- | dt_model | dt_model_add | rf_model | rf_model_add |
| --- | --- | --- | --- | --- |
| 1 | 0.80| 0.76 | 0.88 | 1.00 |
| 2 | 0.53 | 0.48 | 0.71 | 1.00 |
| 3 | 0.66 | 0.48 | 0.78 | 1.00 |