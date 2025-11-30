# 📈 Stock Price Prediction using LSTM

This project implements a Recurrent Neural Network (RNN) using **Long Short-Term Memory (LSTM)** architecture to predict the stock price movements of **Berkshire Hathaway (BRK-B)**.

## 🚀 Overview

The model is trained on historical stock data containing the following features: Open, High, Low, Close, Adj Close, and Volume. The goal is to leverage the data from the past 60 trading days to predict these indicators for the next day.

![Prediction Result](results.jpg)
*(Please replace 'result.png' with the actual filename of your result chart image)*

## 🛠 Tech Stack

* **Language:** Python 3.x
* **Deep Learning:** TensorFlow, Keras
* **Data Processing:** Pandas, NumPy, Scikit-learn
* **Visualization:** Matplotlib

## 📂 Project Structure

* `Predict_Stock_Prices.ipynb`: The main Jupyter Notebook containing data preprocessing, model building, training, and prediction code.
* `Data/train.csv`: Training dataset (Historical data from 1996 to 2016).
* `Data/test.csv`: Testing dataset (Data from 2016 to 2025).

## 🧠 Model Architecture

The **Sequential** model consists of:
1.  **LSTM Layer 1:** 50 units, `return_sequences=True`
2.  **Dropout:** 0.25 (Regularization)
3.  **LSTM Layer 2:** 50 units, `return_sequences=True`
4.  **Dropout:** 0.25
5.  **LSTM Layer 3:** 50 units, `return_sequences=True`
6.  **Dropout:** 0.25
7.  **LSTM Layer 4:** 50 units
8.  **Dropout:** 0.25
9.  **Dense Layer (Output):** 6 units (Predicting 6 features)

## ⚙️ Installation & Usage

1.  Clone the repository:
    ```bash
    git clone [https://github.com/your-username/your-repo-name.git](https://github.com/your-username/your-repo-name.git)
    cd your-repo-name
    ```

2.  Install required packages:
    ```bash
    pip install numpy pandas matplotlib tensorflow scikit-learn
    ```

3.  Run the Jupyter Notebook:
    ```bash
    jupyter notebook Predict_Stock_Prices.ipynb
    ```

## 📊 Results

The model successfully captures the general market trends over the test period (2016 - 2025). The visualization in the notebook demonstrates a close correlation between the **Real** prices (Blue line) and the **Predicted** prices (Red line).

## 📝 Notes

* **Normalization:** Data is scaled to the range [0, 1] using MinMaxScaler to ensure efficient training.
* **Look-back Period:** The model uses a window size (time step) of **60 days**.

---
*Created by [Your Name]*
