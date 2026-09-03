### --------------------------------------------------
### 在command , 執行如下 , 指定Port 為 8080
### streamlit run streamlit-first.py --server.port 8080
### ---------------------------------------------------

import streamlit as st
import time

#st.write("### Hi Tom") #支援markdown
#st.write("Welcome to use streamlit")


st.title("這是title唷")
st.header("這是header!!")
st.subheader("這是subheader")

# 1. 初始化 Session State 狀態
if "show_success" not in st.session_state:
    st.session_state.show_success = False

# 2. 定義點擊按鈕的回呼函式
def handle_click():
    st.session_state.show_success = True

# 3. 建立按鈕，綁定 on_click
st.button("點我儲存資料", on_click=handle_click)
st.write("# Hi Tom") #支援markdown   

# 4. 根據狀態顯示訊息，並在 2 秒後清除
if st.session_state.show_success:
    # 建立空容器並顯示成功訊息
    #msg_placeholder = st.empty()
    msg_placeholder=st.success("儲存成功！")
    
    # 暫停 2 秒
    time.sleep(2)
    
    # 清空容器並重設狀態
    msg_placeholder.empty()
    st.session_state.show_success = False
    
    # 強制重新渲染網頁，確保後續操作不會再次觸發此區塊
    st.rerun()




