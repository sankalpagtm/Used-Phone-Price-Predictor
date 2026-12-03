# 📱 Used Phone Price Predictor

A Machine Learning project that predicts the resale price of used smartphones using **Linear Regression**. The project features an interactive web application built with Streamlit, allowing users to estimate smartphone resale prices based on their specifications and condition.

## 🚀 Live Demo

Try the application here:

**[Used Phone Price Predictor](https://used-phone-price-predictor.streamlit.app/)**

## ✨ Features

- Predict used smartphone resale prices.
- Select smartphone brands and operating systems.
- Enter phone specifications such as RAM, storage, battery capacity, and camera specifications.
- Consider phone release year and usage duration.
- Interactive user interface built with Streamlit.
- Real-time price predictions.

## 🛠️ Tech Stack

- **Programming Language:** Python
- **Data Manipulation:** Pandas, NumPy
- **Machine Learning:** Scikit-learn
- **Data Visualization:** Matplotlib, Seaborn
- **Model Serialization:** Joblib
- **Web Application:** Streamlit
- **Version Control:** Git and GitHub

## 🧠 Machine Learning Workflow

1. Data loading and exploration
2. Exploratory Data Analysis (EDA)
3. Data preprocessing and cleaning
4. Feature selection and encoding
5. Train-test splitting
6. Linear Regression model training
7. Model evaluation
8. Model serialization using Joblib
9. Interactive predictions using Streamlit

## 📊 Model Evaluation

The Linear Regression model was evaluated using a held-out test dataset.

### Evaluation Metrics

| Metric | Score |
|---|---:|
| R² Score | 0.8357 |
| Mean Absolute Error (MAE) | 0.1844 |
| Mean Squared Error (MSE) | 0.0533 |
| Root Mean Squared Error (RMSE) | 0.2309 |

### Results Interpretation

- **R² Score (0.8357):** The model explains approximately 83.57% of the variance in the target variable on the test dataset.
- **MAE (0.1844):** Measures the average absolute difference between actual and predicted values.
- **MSE (0.0533):** Measures the average squared prediction error.
- **RMSE (0.2309):** Measures prediction error magnitude while penalizing larger errors more heavily.

*Note: Error metrics are reported in the target variable's scale. Their interpretation in actual currency depends on whether the target price was transformed or scaled during training.*

## 📂 Project Structure

```text
Used-Phone-Price-Predictor/
│
├── data/
│
├── models/
│
├── notebooks/
│
├── screenshots/
│   ├── home.png
│   └── prediction.png
│
├── app.py
├── requirements.txt
└── README.md
```

## 📸 Application Screenshots

### Home Page

![Home Page](screenshots/home.png)

### Prediction Result

![Prediction Result](screenshots/prediction.png)

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sankalpagtm/Used-Phone-Price-Predictor.git
```

### 2. Navigate to the project directory

```bash
cd Used-Phone-Price-Predictor
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🤖 Model

This project uses **Linear Regression**, a supervised machine learning algorithm, to estimate used smartphone resale prices based on available phone specifications and other relevant features.

The trained model is saved using Joblib and loaded by the Streamlit application to generate predictions.

## ⚠️ Disclaimer

This project was developed for educational purposes as part of my Machine Learning learning journey. Predicted prices are estimates and may not reflect actual smartphone market prices.

## 👨‍💻 Author

**Sankalpa Gautam**

- GitHub: [@sankalpagtm](https://github.com/sankalpagtm)

---

⭐ If you find this project interesting, consider giving the repository a star!