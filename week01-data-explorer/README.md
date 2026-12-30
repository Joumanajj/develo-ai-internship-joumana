![Asteroid near planet Earth](https://miro.medium.com/v2/resize:fit:1100/format:webp/1*AmzjOiY22Y08ANCtvGCqJQ.jpeg)

# NASA Near-Earth Objects Data Explorer

## Week 1 — Develo Systems AI & Software Engineering Internship

**Author:** Joumana JJ

## Project Overview

A Python command-line tool for performing exploratory data analysis
on a NASA Near-Earth Objects dataset.

The application automatically analyses a CSV dataset, displays
statistical information and generates three visualisations.

This project combines my interest in artificial intelligence,
space science and aerospace with data analysis and software
engineering practices.

## Dataset

- Name: NASA - Nearest Earth Objects
- Source: Kaggle
- Publisher: Sameep Vani
- Records: 90,836
- Features: 10
- Original filename: neo_v2.csv
- Local filename: data.csv
- License: [CC0: Public Domain](https://creativecommons.org/publicdomain/zero/1.0/)

Dataset source:
https://www.kaggle.com/datasets/sameepvani/nasa-nearest-earth-objects

## Features

- CSV data loading
- Row count
- Missing value detection
- Column type identification
- Descriptive statistics
- Automated chart generation
- Command-line interface
- Automated testing with Pytest
- Code quality checks with Ruff
- Continuous integration with GitHub Actions

## Technologies

- Python 3.12
- uv
- Pandas
- Matplotlib
- Seaborn
- Pytest
- Ruff
- Git
- GitHub Actions

## How to Run

Requirements: Python 3.12 and uv.

After cloning the repository, run these three commands
from the repository root:

```bash
cd week01-data-explorer
uv sync --locked
uv run explore data.csv
```

The application prints the dataset summary and generates
three PNG charts in the outputs/ directory.

## Generated Visualisations

| Chart | Description |
|---|---|
| distribution.png | Distribution of relative velocities |
| correlation.png | Correlation between numerical features |
| hazardous.png | Potentially hazardous and non-hazardous records |

## Support for Other CSV Datasets

Following the Week 1 code review, the application was improved to support different CSV dataset structures.

- Automatically detects numerical columns using `df.select_dtypes("number")`.
- Generates distribution and correlation charts without requiring NASA-specific column names.
- Preserves the original NASA visualisations when the relevant columns are available.
- Generates a missing-values bar chart for datasets without a boolean hazardous column.
- Handles datasets without numerical columns gracefully.

Two additional automated tests verify these improvements using non-NASA datasets.

## Key Findings

- The dataset contains 90,836 records and 10 features.
- No missing values were identified.
- 81,996 records are classified as non-hazardous.
- 8,840 records are classified as potentially hazardous.
- Approximately 9.73% of records are potentially hazardous.
- The velocity distribution is right-skewed.
- Minimum and maximum estimated diameters are almost
  perfectly correlated.

The dataset contains a class imbalance that would need to be
considered when developing a future machine learning model.

Potentially hazardous classification does not indicate
a predicted collision with Earth.

## Automated Testing

Eight project-specific tests verify:

1. CSV loading
2. Missing file handling
3. Dataset summary generation
4. Missing value detection
5. PNG chart generation
6. Complete application execution
7. Support for non-NASA datasets
8. Handling datasets without numerical columns

Run from the repository root:

```bash
uv run pytest
uv run ruff check .
```

## Continuous Integration

GitHub Actions automatically runs Ruff and Pytest
on pull requests.

## Learning Outcomes

- Exploratory data analysis (EDA)
- Statistical interpretation
- Data visualisation
- Python command-line application development
- Automated software testing
- Dependency management
- Version control
- Continuous integration

## Future Improvements

- Allow users to select specific columns for visualisation.
- Add configurable chart generation.
- Add interactive visualisations.
- Explore machine learning for hazard classification.