
# Laptop Price Predictor 💻📈

A **Machine Learning + Streamlit** web app that predicts the **price of a laptop** based on its specifications (brand, type, RAM, weight, screen features, storage, CPU/GPU, OS, etc.).

The model is trained on a cleaned dataset and exported as a reusable **scikit-learn pipeline** (`pipe.pkl`) so the app can predict instantly.

---

## 🚀 Demo (Run Locally)

```bash
streamlit run app.py
````

After running, open the URL shown in your terminal (usually):

* `http://localhost:8501`

---

## 📁 Project Structure

```text
laptop-price-predictor/
│── app.py                         # Streamlit web app
│── pipe.pkl                       # Trained ML pipeline (preprocessing + model)
│── df.csv                         # Cleaned dataset used for training
│── laptop_data.csv                # Raw/original dataset (or intermediate)
│── laptop-price-predictor.ipynb   # Training + EDA notebook
│── requirements.txt               # Python dependencies
│── setup.sh                       # Deployment setup script (cloud platforms)
│── Procfile                       # Deployment process file
│── README.md                      # Project documentation
│── .gitignore
```

---

## ✅ Features

* Predicts laptop price using **ML regression**
* Handles **categorical + numeric** features using a single pipeline
* Clean & simple **Streamlit UI**
* Saved model (`pipe.pkl`) ready for reuse and deployment
* Notebook included for **EDA + training + experimentation**

---

## 🧾 Input Features Used

The model uses (typical fields from the dataset):

* **Company** (Brand)
* **TypeName** (Notebook / Gaming / Ultrabook / etc.)
* **Ram (GB)**
* **Weight (kg)**
* **Touchscreen** (Yes/No)
* **IPS Panel** (Yes/No)
* **PPI** (Pixels per inch)
* **CPU Brand**
* **HDD (GB)**
* **SSD (GB)**
* **GPU Brand**
* **OS**

**Target column:** `Price`

---

## 🧠 Tech Stack

* **Python**
* **Pandas**, **NumPy**
* **Scikit-learn**
* **Streamlit**
* **Pickle** (model export)

---

## ⚙️ Installation & Setup

### 1) Clone the repository

```bash
git clone https://github.com/<your-username>/laptop-price-predictor.git
cd laptop-price-predictor
```

### 2) Create a virtual environment (recommended)

**Windows (PowerShell / CMD):**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the App

```bash
streamlit run app.py
```

---

## 🧩 How the Model Works (High Level)

1. Data cleaning + feature engineering (example: PPI calculation, binary flags like IPS/Touchscreen, storage extraction)
2. Train/Test split
3. Preprocessing:

   * **OneHotEncoding** for categorical features
   * Numeric features passed through
4. Regression model trained
5. Exported as:

   * `pipe.pkl` (preprocessing + model together)

---

## 🧪 Training / Notebook

To explore training and modify the model:

1. Open: `laptop-price-predictor.ipynb`
2. Run cells to reproduce preprocessing + training
3. Export updated pipeline to `pipe.pkl`
4. Re-run the Streamlit app

---

## ☁️ Deployment Notes

This repo already includes:

* `Procfile`
* `setup.sh`

These are commonly used for deployment on platforms like **Heroku / Render** etc.

If deploying on **Streamlit Community Cloud**, usually you only need:

* `app.py`
* `requirements.txt`
* `pipe.pkl`

---

## 🛠️ Common Issues

### Streamlit command not found

Install streamlit:

```bash
pip install streamlit
```

### Pickle load error

This often happens due to version mismatch. Fix by:

* Using the same versions from `requirements.txt`
* Or retraining and re-exporting `pipe.pkl` in your current environment

---

## 📄 License

This project is for **educational purposes**.
If you use the dataset publicly/commercially, please add proper dataset/source attribution.

---

## 👤 Author

**Aakash Kumawat**
