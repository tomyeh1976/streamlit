### --------------------------------------------------
### 在command , 執行如下 , 指定Port 為 8080
### streamlit run streamlit_app.py --server.port 8080
### ---------------------------------------------------
#
import streamlit as st
import time

# --- PAGE SETUP ---
home_page = st.Page(
    page="views/home.py",
    title="Home",
    icon=":material/home:",
    
)

about_page = st.Page(
    page="views/about_me.py",
    title="About Me",
    icon=":material/account_circle:", 
    default=True,
)

project_1_page = st.Page(
    page="views/sales_dashboard.py",
    title="Sales Dashboard",
    icon=":material/bar_chart:",
)

project_2_page = st.Page(
    page="views/chatbot.py",
    title="Chat Bot",
    icon=":material/smart_toy:",
)
# --- NAVIGATION SETUP [WITHOUT SECTIONS] ---


#pg = st.navigation(pages=[home_page, about_page, project_1_page, project_2_page])


pg = st.navigation(
	{
		"Home":[home_page],
		"關於我":[about_page],
		"選單":[project_1_page,project_2_page], 
	}
)

# --- AHARED ON ALL PAGES --
st.logo("assets/logo.png")
st.sidebar.text("made with 🍓 by Tom")


# --- RUN NAVIGATION ---
pg.run()