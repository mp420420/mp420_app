import streamlit as st
import pandas as pd

st.title("📊 我的線上 Excel 表格")

data = {
    "月份": ["一月", "二月", "三月"],
    "營收": [10000, 15000, 12000],
    "成本": [8000, 9000, 10000]
}
df = pd.DataFrame(data)

edited_df = st.data_editor(df, num_rows="dynamic")
edited_df["淨利"] = edited_df["營收"] - edited_df["成本"]

st.write("### 結算結果：")
st.dataframe(edited_df)
