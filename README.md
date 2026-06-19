# Analysis of Covid-19 Deaths Across Different Continents

**Author:** Irzam Latif  

---

## 📌 Project Introduction
This project provides a comprehensive analysis of Covid-19 mortality patterns across global continents. Using a public dataset spanning from **January 2020 to mid-2023**, the study tracks global trends, continental distribution, data variability, and statistical summaries of daily and cumulative deaths to identify how geographical and regional factors influenced the pandemic's impact.

---

## 📊 Dataset Overview & Access
Because the underlying dataset is quite large, it is not hosted directly inside this repository. 

* **Dataset Source:** You can download the source dataset directly from [Kaggle's World COVID-19 Dataset](https://www.kaggle.com/datasets/imdevskp/corona-virus-report).
* **Total Records Analyzed:** 302,749 rows (after extensive cleaning to filter out non-continental and aggregate regional entries).
* **Key Features Utilized:** `date`, `continent`, `total_deaths`, `new_deaths`, and `population`.

---

## 📈 Key Findings & Embedded Visualizations
*Note: All data visualizations (Figures 1-5) are generated programmatically and can be viewed directly within the analysis notebook.*

### 1. Global Cumulative Death Trends (Figure 1)
* **Early 2020:** Minimal to zero deaths recorded from January to March 2020, with the upward trajectory officially starting around April 2020.
* **Peak Period:** A steep, steady upward acceleration in global cumulative deaths was observed from late 2020 until mid-2022, marking the most severe phases of the pandemic.

### 2. Continental Total Deaths Comparison (Figure 2)
* **Highest Mortality:** North America and South America registered the highest cumulative death toll. North America surpassed **1 million deaths**, while South America recorded approximately **650,000 (6.5 lac)** deaths.
* **Moderate to Lowest Mortality:** Asia and Europe followed closely behind the Americas, while Africa and Oceania experienced significantly fewer total deaths.

### 3. Daily New Deaths Variability (Figure 3 - Box Plot)
* **High Volatility:** The box plot analysis reveals that **North America, South America, Asia, and Europe** exhibited wide variability and high numbers of daily new deaths. 
* **Outliers:** The most extreme outliers in daily mortality spikes were concentrated heavily in North and South American data.
* **Stable Regions:** Africa and Oceania maintained a tight, stable, and low distribution of daily deaths.

### 4. Global Share of Mortality (Figure 4 - Pie Chart)
The global distribution of Covid-19 deaths highlights a severe concentration in the Western Hemisphere and Europe:
* **North America:** 39.0% *(Highest globally)*
* **South America:** 24.4%
* **Asia:** 18.5%
* **Europe:** 13.9%
* **Africa & Oceania:** Minimal impact relative to global totals.

### 5. Regional Statistical Summary (Figure 5 - Table)
A breakdown of the metrics (`mean`, `max`, and `median` of daily deaths) highlights unique structural differences:
* **Max Spike:** **South America** recorded the highest single-day maximum death count, followed by Asia and Europe.
* **Average Daily Burden:** **Europe** maintained the highest *average (mean)* daily death count throughout the timeline, while Oceania recorded the lowest.

---

## 📋 Conclusions & Insights
* **High-Impact Zones:** The Americas, Europe, and Asia bore the brunt of the pandemic's mortality. These figures could be attributed to various structural factors, including aging populations, high population densities, environmental circumstances, and varying efficacy in early disease mitigation strategies.
* **Low-Impact Zones:** The noticeably lower death rates in Africa and Oceania suggest a combination of potential demographic benefits (e.g., younger average population structures) or highly successful early mitigation and isolation approaches.

---

## 📂 Repository Structure
```text
├── notebooks/
│   └── covid_death_analysis.ipynb     # Main notebook containing cleaning, analysis, and Figures 1-5
└── README.md                          # Project documentation
