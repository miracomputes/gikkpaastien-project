# Running instructions
The packages and the versions used for this project can be found in requirements.txt. The packages used are pandas, numpy and matplotlib. 

There are in total three notebooks in this project: Del 1, Del 2 and Del 3. The notebooks should be read and run in the order listed in the previous sentence. 
- Del 1 contains the soultion of the task 1.1 and the begninning of 1.2 (see the notebook for further details). 
- Del 2 contains the remaining solution of task 1.2 and 1.3. 
- Del 3 contains the solution of task 2. 

The blocks in the notebook should be run in chronlogically order. 

# Data
The World Development Indicators (WDI) database, published by the World Bank, is a comprehensive collection of global development data, providing key economic, social, and environmental statistics. It includes over 1,500 indicators covering more than 200 countries and territories, with data spanning several decades.

The [WDI](https://datacatalog.worldbank.org/search/dataset/0037712/world-development-indicators) dataset can be found [here](https://datacatalogfiles.worldbank.org/ddh-published/0037712/DR0095335/WDI_CSV_2026_02_25.zip). The datasets should be placed inside the [data/](data/)-folder. Download manually or use the [download](scripts/download_data.py) script.

The most important file is the `WDICSV.csv`-file.

# Tasks

Below is a couple of questions we want you to answer. After delivery, you will present your findings and we will discuss your code, analysis and implematation. You can use whatever tool you want to when solving the tasks, but it is expected that you can explain your solution(s) in detail.

1.
    1. Which country has experienced the largest increase in access to electricity?
    2. Find the 10 countries with the best access to electricity and the 10 countries with the worst access to electricity over the last 20 years. For those 20 countries, create and present a new dataset containing the indicators below. Add a row containing the yearly mean.
        - Access to electricity (% of population)
        - Current account balance (% of GDP)
        - Women Business and the Law Index Score (scale 1-100)
        - Consumer price index
        - Interest rate spread
    3. Identify other indicators that correlate with access to electricity. Show the correlation coefficients and discuss issues of causality and possible confounding factors.
2. Can you find anything else interesting in the data? Present your findings with plots and accompanying analysis.

# Delivery format
Deliver your solution as one or more Jupyter notebooks (or .Rmd) that run end-to-end. Place them in the [notebooks/](notebooks/)-folder. [README.md](README.md) must contain installation and running instructions. Your delivery is a zipped file containing the entire repository.

## Repository layout
```
my-solution-project/
├── .python-version (option A - see description below)
├── pyproject.toml (option A)
├── requirements.txt (option B)
├── python_version.txt (option B)
├── renv.lock (option C)
├── README.md
├── notebooks/
|   └── <.ipynb-notebooks or .Rmd-files>
├── scripts/
|   ├── <any additional scripts>
|   └── download_data.py
└── data/
    ├── <your generated dataset(s)>
    └── <extracted csv-files - you do not have to deliver these>
```

Each notebook must be runnable from a fresh environment (after installing dependencies).
At top of each notebook include:
- Purpose and short description
- Instructions (if any)

Place all input files under [data/](data/).
Reference data using relative paths in code, e.g.:

```Python
pd.read_csv("data/custom_data.csv")
Path("data/my_folder/custom_data.csv")
```

## Dependencies
The notebooks must be runnable. You can specify dependencies in three ways:

### Option A — Python: pyproject.toml + .python-version

**pyproject.toml**:
- include project metadata and dependencies (e.g. by using [uv](https://docs.astral.sh/uv/)).

**.python-version**:
- single line with the python version (e.g., 3.11.4).

### Option B — Python: requirements.txt + python_version.txt

**requirements.txt**:

- List pip-installable packages (one per line, with versions pinned when possible).

Example:
```
pandas==2.1.0
scikit-learn==1.2.2
```
**python_version.txt**:

- Single line with the major.minor version used (e.g., 3.11)

### Option C — R: renv.lock
We need to be able to run/compile your .Rmd-files.

- Use renv when creating a project.
- Include `renv.lock` when you zip your project (and any other config-files needed for reproducing the environment).

Remember to update `renv.lock`-file when installing packages.

# Do not include binary files - Good luck!