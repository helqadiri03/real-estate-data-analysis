# Real Estate Data Analysis

A Streamlit application for analyzing Tanger real estate data. The project is organized into five functional parts to improve modularity and user experience.

## Project structure

1. `Main.py` - Home page, dataset upload, and quick preview.
2. `pages/2_Data_Visualisation.py` - Data visualization with categorical and numerical charts.
3. `pages/3_Filtrage_Par_Prix_de_Ventes.py` - Sales price filtering interface.
4. `pages/4_Filtrage_Par_Prix_de_location.py` - Rental price filtering interface.
5. `pages/5_Filtrage_Par_Zone.py` - Zone-based analysis and detailed area insights.

## Features

- Upload an Excel dataset directly from the main page.
- Preview the dataset after upload or use the default included file `Data_visual_clean.xlsx`.
- Visualize categorical and numerical data with Plotly and Matplotlib charts.
- Filter real estate records by zone, surface area, sale price, and rental price.
- Inspect properties by commercial action within each zone.

## Installation

1. Create a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the app

```bash
streamlit run Main.py
```

## Git workflow by part

### Part 1: Main page and upload flow

```bash
git add Main.py read_file.py
git commit -m "Part 1: Add main page upload support and default data preview"
``` 

### Part 2: Data visualization page

```bash
git add pages/2_Data_Visualisation.py
git commit -m "Part 2: Improve data visualization and support uploaded dataset"
```

### Part 3: Sales price filtering page

```bash
git add pages/3_Filtrage_Par_Prix_de_Ventes.py
git commit -m "Part 3: Add sales price filtering with uploaded file support"
```

### Part 4: Rental price filtering page

```bash
git add pages/4_Filtrage_Par_Prix_de_location.py
git commit -m "Part 4: Add rental price filtering with uploaded file support"
```

### Part 5: Zone analysis page

```bash
git add pages/5_Filtrage_Par_Zone.py
git commit -m "Part 5: Add zone analysis and area-based property insights"
```

### Push to GitHub

```bash
git branch -M main
git remote add origin https://github.com/helqadiri03/real-estate-data-analysis.git
git push -u origin main
```

## Notes

- The default dataset file is `Data_visual_clean.xlsx`.
- If you upload a file, it will be used throughout the app pages as long as the session is active.
- Keep the Excel file columns consistent with the current page filters (`Zone`, `Surface`, `Prix de vente`, `Prix de location ( pu*superficie)`, `Action commerciale`).
