import pandas as pd
st = pd.read_csv("anime-dataset-2023.csv")
st = st[st["Genres"].notna() & st["Score"].notna()]
st["Genres"] = st["Genres"].str.split(", ")
st = st.explode("Genres")
result = st.groupby("Genres")["Score"].mean()
result = result.sort_values(ascending=False)
print(result)