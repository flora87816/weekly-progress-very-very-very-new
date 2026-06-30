import streamlit as st
import pandas as pd

# 設定網頁標題
st.set_page_config(page_title="每週進度追蹤", layout="centered")
st.title("📊 每週進度數據看板")
st.write("此網頁每週自動讀取最新上傳的數據。")

# 讀取 CSV 檔案
try:
    # 確保每次都讀取最新檔案，不使用快取
    df = pd.read_csv("weekly_data.csv")
    
    # 顯示最新一週的摘要
    st.subheader("📌 最新數據摘要")
    latest_row = df.iloc[-1]
    st.metric(label=f"最新進度 ({latest_row.get('Week', '未知')})", value=f"{latest_row.get('Progress', 0)} %")

    # 繪製折線圖
    st.subheader("📈 進度趨勢圖")
    if 'Week' in df.columns and 'Progress' in df.columns:
        # 將 Week 設為索引以便在圖表上當作 X 軸
        chart_data = df.set_index('Week')[['Progress']]
        st.line_chart(chart_data)
    
    # 顯示完整數據表格
    st.subheader("📋 歷史數據明細")
    st.dataframe(df, use_container_width=True)

except Exception as e:
    st.error(f"讀取資料檔案失敗，請檢查 weekly_data.csv 是否正確上傳。錯誤訊息: {e}")
