# Python Programming – Unit 5 Practical

**Name:** Kunal Kumar Sinha  
**Roll Number:** RU-25-10727  
**Unit:** 5  
**Language:** Python

## 📌 Overview

This repository contains Python practical programs based on data analysis, data cleaning, statistical calculations, and data visualization using Python libraries.

## 🛠️ Technologies & Libraries Used

- Python 3
- Pandas – Data manipulation and analysis
- NumPy – Numerical calculations
- Matplotlib – Data visualization
- OS – File path management (built-in Python module)

## 📂 Project Structure

```text
Unit_5/
│
├── Q5_1.py
├── Q5_2.py
├── bar_chart.png
├── pie_chart.png
├── histogram.png
└── README.md
```

## 🧪 Practical 5.1 – Sales Data Analysis

**File:** `Q5_1.py`

### Objectives

- Create a sales dataset using Pandas.
- Add duplicate records.
- Remove duplicate records.
- Handle missing values using median.
- Calculate total sales using Series arithmetic.
- Access data using `loc` and `iloc`.
- Perform region-wise and category-wise grouping.
- Generate statistical descriptions using `describe()`.

### Libraries

```python
import pandas as pd
import numpy as np
```

### Execution

```bash
python Q5_1.py
```

## 📊 Practical 5.2 – Student Performance Analysis

**File:** `Q5_2.py`

### Objectives

- Create a student performance dataset.
- Calculate total marks and percentages.
- Assign grades based on student percentages.
- Calculate subject-wise average marks.
- Analyze grade distribution.
- Generate graphical representations.

### Libraries

```python
import pandas as pd
import matplotlib.pyplot as plt
import os
```

### Graphs Generated

**1. Bar Chart – Average Marks per Subject**

Displays the average marks obtained in Python, Java, Maths, English, and Science.

![Bar Chart](bar_chart.png)

**2. Pie Chart – Grade Distribution**

Displays the percentage distribution of student grades.

![Pie Chart](pie_chart.png)

**3. Histogram – Student Percentage Distribution**

Displays the frequency distribution of student percentages.

![Histogram](histogram.png)

### Execution

```bash
python Q5_2.py
```

## ⚙️ Installation and Setup

### Step 1: Install Python

Download Python from:

https://www.python.org/downloads/

### Step 2: Install Required Libraries

Open the VS Code terminal and execute:

```bash
pip install pandas numpy matplotlib
```

### Step 3: Run the Programs

Run the programs separately:

```bash
python Q5_1.py
```

```bash
python Q5_2.py
```

## 🎯 Learning Outcomes

After completing these practicals, the following concepts are understood:

- DataFrames and Series in Pandas.
- Data cleaning and preprocessing.
- Handling missing and duplicate values.
- Data grouping and aggregation.
- Statistical analysis.
- Data visualization using Matplotlib.
- Bar charts, pie charts, and histograms.

## 👨‍💻 Author

**Kunal Kumar Sinha**  
B.Tech – Computer Science & Engineering  
Roll Number: RU-25-10727

---

*Python Programming – Unit 5 Practical Work*
