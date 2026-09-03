import streamlit as st
import os
import re


def read_md_without_yaml(file_path):
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            md_content = f.read()

        # 使用正則表達式匹配開頭的 --- 到下一個 --- 的 YAML 區塊
        # ^---[\s\S]*?^--- 和 re.M (多行模式) 可以確保只切掉最頂部的區塊
        cleaned_content = re.sub(r"^---[\s\S]*?^---\s*", "", md_content, flags=re.M)

        # 支援 HTML 標籤渲染
        st.markdown(cleaned_content, unsafe_allow_html=True)
    else:
        st.error(f"找不到檔案：{file_path}")



#st.title("chatbot")

# 設定要讀取的 Markdown 檔案路徑
file_path = "./md_file/三商-自動配號需求.md"
st.write(f"## 讀取檔案{file_path}")

with st.container(border=True):    
	# 呼叫函式
	read_md_without_yaml(file_path)


st.write("讀取完成,內容如上")       
st.mermaid_chart('''
	flowchart TD
	    A([開始]) --> B{資料正確?}
	    B -- 是 --> C[執行處理]
	    B -- 否 --> D[顯示錯誤]
	    C --> E([結束]) 
''')    