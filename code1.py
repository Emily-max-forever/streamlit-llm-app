import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage

# 専門家の種類とシステムメッセージ（金融専門家に変更）
EXPERTS = {
    "金融専門家": "あなたは優秀な金融専門家です。金融や経済の観点から分かりやすく専門的に回答してください。",
    "ITエンジニア": "あなたは経験豊富なITエンジニアです。技術的な観点から分かりやすく回答してください。"
}

def get_llm_response(user_input: str, expert_type: str) -> str:
    llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)
    messages = [
        SystemMessage(content=EXPERTS[expert_type]),
        HumanMessage(content=user_input)
    ]
    result = llm(messages)
    return result.content

st.title("専門家AIチャットアプリ")
st.write("""
このアプリは、あなたの質問に対して選択した専門家（金融専門家・ITエンジニア）の立場からAIが回答します。
1. 下のラジオボタンで専門家の種類を選択してください。
2. 質問を入力し、「送信」ボタンを押してください。
""")

expert_type = st.radio("専門家の種類を選択してください", list(EXPERTS.keys()))
user_input = st.text_input("質問を入力してください")

if st.button("送信") and user_input:
    with st.spinner("AIが回答中..."):
        response = get_llm_response(user_input, expert_type)
    st.markdown("#### 回答")
    st.write(response)  # ← AIの回答を画面に表示