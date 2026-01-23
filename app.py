import streamlit as st
import pickle
import numpy as np
import pandas as pd

# Load trained pipeline
pipe = pickle.load(open('pipe.pkl', 'rb'))

# Load dataframe (only for dropdown values)
df = pd.read_csv('df.csv')

st.title("💻 Laptop Price Predictor")

company = st.selectbox('Brand', df['Company'].unique())
type_name = st.selectbox('Type', df['TypeName'].unique())
ram = st.selectbox('RAM (GB)', [2,4,6,8,12,16,24,32,64])
weight = st.number_input('Weight of Laptop (kg)', 0.5, 5.0, 1.5)

touchscreen = st.selectbox('Touchscreen', ['No', 'Yes'])
ips = st.selectbox('IPS', ['No', 'Yes'])

screen_size = st.slider('Screen Size (inches)', 10.0, 18.0, 13.0)

resolution = st.selectbox(
    'Screen Resolution',
    ['1920x1080','1366x768','1600x900','3840x2160',
     '3200x1800','2880x1800','2560x1600','2560x1440','2304x1440']
)

cpu = st.selectbox('CPU Brand', df['Cpu brand'].unique())
gpu = st.selectbox('GPU Brand', df['Gpu brand'].unique())
os = st.selectbox('Operating System', df['os'].unique())

hdd = st.selectbox('HDD (GB)', [0,128,256,512,1024,2048])
ssd = st.selectbox('SSD (GB)', [0,128,256,512,1024])

if st.button('Predict Price'):
    touchscreen = 1 if touchscreen == 'Yes' else 0
    ips = 1 if ips == 'Yes' else 0

    X_res, Y_res = map(int, resolution.split('x'))
    ppi = ((X_res**2 + Y_res**2) ** 0.5) / screen_size

    # 🔥 VERY IMPORTANT: build FULL feature set
    input_dict = {
        'Company': company,
        'TypeName': type_name,
        'Ram': ram,
        'Weight': weight,
        'Touchscreen': touchscreen,
        'Ips': ips,
        'ppi': ppi,
        'Cpu brand': cpu,
        'HDD': hdd,
        'SSD': ssd,
        'Gpu brand': gpu,
        'os': os,

        # Memory engineered features (MUST exist)
        'Layer1HDD': 0,
        'Layer1SSD': 0,
        'Layer1Hybrid': 0,
        'Layer1Flash_Storage': 0,
        'Layer2HDD': 0,
        'Layer2SSD': 0,
        'Layer2Hybrid': 0,
        'Layer2Flash_Storage': 0
    }

    query_df = pd.DataFrame([input_dict])

    price = np.exp(pipe.predict(query_df)[0])
    st.success(f"💰 Estimated Price: ₹ {int(price):,}")
