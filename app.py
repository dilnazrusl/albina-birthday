import base64, glob, json, os
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="С днём рождения, Альбина 🎂", page_icon="🎂", layout="wide",
                   initial_sidebar_state="collapsed")

# убираем всё лишнее от Streamlit и растягиваем сайт на весь экран
st.markdown("""
<style>
header, footer, #MainMenu, [data-testid="stToolbar"], [data-testid="stDecoration"],
[data-testid="stStatusWidget"] {display:none !important;}
.block-container {padding:0 !important; max-width:100% !important;}
[data-testid="stAppViewContainer"], .stApp {background:#fff;}
iframe {position:fixed; inset:0; width:100vw !important; height:100dvh !important; border:0;}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def build():
    here = os.path.dirname(os.path.abspath(__file__))
    html = open(os.path.join(here, "index.html"), encoding="utf-8").read()
    uris = []
    for p in sorted(glob.glob(os.path.join(here, "photos", "*.jpg"))):
        uris.append("data:image/jpeg;base64," + base64.b64encode(open(p, "rb").read()).decode())
    old = "const files=Array.from({length:20},(_,i)=>`photos/p${String(i+1).padStart(2,'0')}.jpg`);"
    assert old in html
    return html.replace(old, "const files=" + json.dumps(uris) + ";")

components.html(build(), height=800, scrolling=False)
