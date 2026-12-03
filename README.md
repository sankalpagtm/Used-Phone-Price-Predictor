# Used Phone Price Predictor 📱

A beginner-friendly Machine Learning project that predicts the resale price of used smartphones using **Linear Regression** and provides an interactive interface built with Streamlit.

## Features

- Predict used smartphone prices.
- Select smartphone brands and operating systems.
- Enter phone specifications such as RAM, storage, battery capacity and camera specifications.
- Account for phone release year and usage duration.
- Interactive web interface using Streamlit.

## Tech Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Joblib
- Streamlit

## Machine Learning Workflow

1. Data loading and exploration
2. Data preprocessing
3. Feature selection and encoding
4. Train-test splitting
5. Linear Regression model training
6. Model serialization using Joblib
7. Interactive predictions using Streamlit

## Project Structure

```text
Used-Phone-Price-Predictor/
├── data/
├── models/
├── notebooks/
├── app.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/sankalpagtm/Used-Phone-Price-Predictor.git
```

Navigate to the project:

```bash
cd Used-Phone-Price-Predictor
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Model

This project uses Linear Regression to estimate smartphone resale prices.


## Live Demo

Try the application here:

[Used Phone Price Predictor](https://used-phone-price-predictor.streamlit.app/)

## Application Screenshots

### Home Page
![Home](screenshots/home.png)

### Prediction Result
![Prediction](screenshots/prediction.png)

## Disclaimer

This is an educational machine learning project. Predictions are estimates and may not reflect actual market prices.

## Author

Sankalpa Gautam

GitHub: https://github.com/sankalpagtm