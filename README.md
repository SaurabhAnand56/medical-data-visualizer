# Medical Data Visualizer

A Python project that visualizes medical examination data, analyzing the relationship between cardiovascular disease and various health metrics.

## Project Overview

This project processes medical examination data and creates visualizations to explore patterns in cardiovascular disease outcomes based on patient health measurements, lifestyle factors, and medical indicators.

### Dataset Description

The dataset contains medical examination records with the following features:

| Feature | Type | Description | Values |
|---------|------|-------------|--------|
| Age | Objective | Patient age in days | int (days) |
| Sex | Objective | Patient gender | 1 (female), 2 (male) |
| Height | Objective | Patient height | int (cm) |
| Weight | Objective | Patient weight | float (kg) |
| Systolic BP | Examination | Systolic blood pressure | int (mmHg) |
| Diastolic BP | Examination | Diastolic blood pressure | int (mmHg) |
| Cholesterol | Examination | Cholesterol level | 1: normal, 2: above normal, 3: well above normal |
| Glucose | Examination | Glucose level | 1: normal, 2: above normal, 3: well above normal |
| Smoking | Subjective | Smoking status | binary |
| Alcohol Intake | Subjective | Alcohol consumption | binary |
| Physical Activity | Subjective | Physical activity level | binary |
| Cardiovascular Disease | Target | Presence of cardiovascular disease | binary |

## Features

### 1. Data Processing
- Calculates BMI-based overweight indicator
- Normalizes cholesterol and glucose values to binary (0/1)
- Cleans data by removing outliers and invalid readings

### 2. Categorical Plot
- Visualizes the distribution of health metrics
- Compares outcomes for patients with and without cardiovascular disease
- Shows data across 6 different categorical features

### 3. Heat Map
- Generates correlation matrix of all health variables
- Filters data to remove outliers (2.5th-97.5th percentiles)
- Validates blood pressure readings (systolic ≥ diastolic)
- Displays correlation patterns using a symmetrical heatmap

## Requirements

- Python 3.7+
- pandas
- seaborn
- matplotlib
- numpy

## Installation

1. Clone the repository:
```bash
git clone https://github.com/SaurabhAnand56/medical-data-visualizer.git
cd medical-data-visualizer
```

2. Create a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the main script to generate visualizations:

```bash
python main.py
```

This will generate two visualization files:
- `catplot.png` - Categorical plot showing health metrics by disease outcome
- `heatmap.png` - Correlation heatmap of all variables

### Using the Module Directly

```python
from medical_data_visualizer import draw_cat_plot, draw_heat_map

# Generate categorical plot
draw_cat_plot()

# Generate correlation heatmap
draw_heat_map()
```

## Testing

Run the test suite to verify all functionality:

```bash
python test_main.py
```

The test suite includes:
- Data column verification
- Overweight calculation validation
- Normalization of cholesterol and glucose values
- Visualization file generation
- Data loading verification

## Project Structure

```
medical-data-visualizer/
├── medical_data_visualizer.py    # Main visualization module
├── medical_examination.csv        # Medical examination dataset
├── main.py                        # Entry point
├── test_main.py                   # Unit tests
├── requirements.txt               # Python dependencies
├── README.md                      # This file
└── .gitignore                     # Git ignore rules
```

## Output

### Categorical Plot (catplot.png)
Multi-panel visualization showing the distribution of 6 categorical health features, separated by cardiovascular disease outcome. Each panel shows counts of patients with absence (0) or presence (1) of disease.

### Heat Map (heatmap.png)
Correlation matrix visualization showing relationships between all numeric variables in the dataset. Values range from -1 (negative correlation) to 1 (positive correlation), with color intensity indicating strength.

## Data Cleaning Rules

The heat map applies the following data cleaning filters:

1. **Blood Pressure Validation**: Removes records where systolic pressure < diastolic pressure
2. **Cholesterol Filter**: Only includes records with cholesterol > 1 (non-zero values)
3. **Glucose Filter**: Only includes records with glucose > 1 (non-zero values)
4. **Height Outliers**: Removes heights < 2.5th percentile and > 97.5th percentile
5. **Weight Outliers**: Removes weights < 2.5th percentile and > 97.5th percentile

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Learning Resources

- [Python for Everybody Video Course](https://www.freecodecamp.org/python-data-analysis-course/) - 10 hours
- [How to Analyze Data with Python Pandas](https://www.freecodecamp.org/learn/data-analysis-with-python/) - 10 hours

## Acknowledgments

- Dataset inspired by cardiovascular disease research
- Built using pandas, seaborn, and matplotlib libraries
