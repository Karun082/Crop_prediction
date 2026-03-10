# 🌾 Crop Recommendation System

A machine learning-based crop recommendation system that predicts the most suitable crop to grow based on soil and environmental conditions.

---

## 📌 Overview

This project uses a **Random Forest Classifier** to recommend the best crop based on input parameters like temperature and pH value. The model is trained on a dataset containing various soil nutrients, climate, and crop labels.

---

## 📂 Project Structure

```
├── crop_recommendation.py    # Main ML script
├── Crop_Recommendation.csv   # Dataset
└── README.md
```

---

## 📊 Dataset

The dataset contains **2200+ records** with the following features:

| Feature       | Description                        |
|---------------|------------------------------------|
| `Nitrogen`    | Nitrogen content in soil (N)       |
| `Phosphorus`  | Phosphorus content in soil (P)     |
| `Potassium`   | Potassium content in soil (K)      |
| `Temperature` | Temperature in °C                  |
| `Humidity`    | Relative humidity in %             |
| `pH_Value`    | Soil pH value                      |
| `Rainfall`    | Rainfall in mm                     |
| `Crop`        | Target label — recommended crop    |

---

## 🤖 Model

- **Algorithm:** Random Forest Classifier
- **Library:** scikit-learn
- **Input Features Used:** `Temperature`, `pH_Value`
- **Target:** `Crop`
- **Train/Test Split:** 80% / 20%

---

## ⚙️ Installation & Usage

### 1. Clone the repository
```bash
git clone https://github.com/your-username/crop-recommendation.git
cd crop-recommendation
```

### 2. Install dependencies
```bash
pip install pandas numpy scikit-learn
```

### 3. Run the script
```bash
python crop_recommendation.py
```

### 4. Enter inputs when prompted
```
Enter the following details:
Temperature (°C): 25
pH value: 6.5

✅ Recommended Crop:-- Rice
```

---

## 📈 Model Performance

The model is evaluated using **accuracy score** on the test set. Performance may vary depending on the input features selected.

> 💡 **Tip:** Including more features (e.g., Nitrogen, Humidity, Rainfall) can significantly improve prediction accuracy.

---

## 🔮 Future Improvements

- [ ] Add all 7 features as inputs for higher accuracy
- [ ] Build a web interface using Flask or Streamlit
- [ ] Integrate with IoT sensors for real-time recommendations
- [ ] Add model comparison (SVM, KNN, Decision Tree)
- [ ] Deploy as a mobile-friendly web app

---

## 🧑‍💻 Tech Stack

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-orange?logo=scikit-learn)
![Pandas](https://img.shields.io/badge/Pandas-Data-green?logo=pandas)
![NumPy](https://img.shields.io/badge/NumPy-Array-blue?logo=numpy)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 🙌 Acknowledgements

- Dataset sourced for agricultural crop prediction research.
- Inspired by smart farming and precision agriculture initiatives.
