import streamlit as st
from PIL import Image

st.title(' サプーアプリ')
st.caption('これはテストアプリです')
st.subheader('自己紹介')
st.text('これは紹介ページです。')

code = '''
import streamlit as st

st.title('サプーアプリ')
'''
st.code(code,language='python')


st.video('https://youtu.be/4nsTce1Oce8?si=A1vtaW9TVtrprRRW')
name = st.text_input("石原")
print(name)
st.text(f'こんにちは{name}さん')