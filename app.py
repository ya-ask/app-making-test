import streamlit as st

st.title("はじめての公開Webアプリ")

# 画面に入力欄を作る
name = st.text_input("あなたの名前を入力してください")

# ボタンが押されたときの処理
if st.button("あいさつする"):
    if name:
        st.success(f"こんにちは、{name}さん！ローンチ大成功ですね！")
    else:
        st.warning("名前を入力してください！")
