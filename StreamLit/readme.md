# 🌸 Iris Species Prediction using Streamlit

A simple **Machine Learning web application** built using **Streamlit** that predicts the species of an Iris flower based on its sepal and petal measurements.

## 🚀 Features

* Interactive Streamlit web interface
* Sidebar sliders for entering flower measurements
* Uses the built-in **Iris dataset** from scikit-learn
* Uses **Random Forest Classifier** for prediction
* Displays the predicted Iris species

## 🛠️ Technologies Used

* Python
* Streamlit
* Pandas
* Scikit-learn
* Random Forest Classifier

## 📊 Input Features

The application takes the following four features:

* Sepal Length
* Sepal Width
* Petal Length
* Petal Width

Based on these values, the model predicts the Iris species.

## 🧠 Machine Learning Model

The project uses:

```python
RandomForestClassifier()
```

The model is trained using the **Iris dataset** provided by `sklearn.datasets`.

The three possible predictions are:

* `setosa`
* `versicolor`
* `virginica`

## 📂 Project Structure

```text
Iris-Streamlit/
│
├── main.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation

Clone the repository:

```bash
git clone <YOUR_REPOSITORY_URL>
cd Iris-Streamlit
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## ▶️ Run the Application

Run the following command:

```bash
streamlit run main.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## 📦 Requirements

Your `requirements.txt` can contain:

```text
streamlit
pandas
scikit-learn
```

## 🔮 Future Improvements

* Add model accuracy and evaluation metrics
* Display prediction probabilities
* Add visualizations of the Iris dataset
* Allow users to upload datasets
* Compare multiple ML classification algorithms

## 👨‍💻 Author

**Satwik Reddy**

⭐ If you found this project useful, consider giving the repository a star!
