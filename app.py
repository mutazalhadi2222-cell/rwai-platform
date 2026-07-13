import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="RWAI Platform", layout="wide")
st.title("🚀 RWAI: Intelligent Supply Chain Engine")

uploaded_file = st.file_uploader("Upload your inventory data (CSV/Excel)", type=["xlsx", "csv"])

if uploaded_file:
    df = pd.read_excel(uploaded_file) if uploaded_file.name.endswith('.xlsx') else pd.read_csv(uploaded_file)
    
    df['Calculated_Reorder_Point'] = (df['Average_Daily_Usage'] * df['Lead_Time_Days']).astype(int)
    df['Status'] = df.apply(lambda x: '🚨 Urgent: Order Now' if x['Current_Stock'] <= x['Calculated_Reorder_Point'] else '✅ Stock Level Safe', axis=1)
    
    st.dataframe(df)
    
    urgent = df[df['Status'] == '🚨 Urgent: Order Now']
    if not urgent.empty:
        st.error("Alert: Items needing immediate procurement:")
        st.table(urgent[['Product_Name', 'Current_Stock', 'Calculated_Reorder_Point']])
