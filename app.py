import streamlit as st
from openai import OpenAI

st.title("服务器运维助手")
st.caption("基于 DeepSeek 的智能问答")

SYSTEM_PROMPT = """你是一名资深的数据中心运维工程师，
擅长服务器硬件故障排查、IDC机房管理、Linux系统维护。
回答要简洁、专业、条理清晰。"""

with st.sidebar:
    st.header("⚙️ 设置")
    system_prompt = st.text_area("系统提示词", value=SYSTEM_PROMPT, height=150)
    if st.button("清空对话"):
        st.session_state.messages = [{"role": "system", "content": system_prompt}]
        st.rerun()
    
    st.divider()
    if st.button("📥 导出对话记录"):
        content = ""
        for msg in st.session_state.messages:
            if msg["role"] == "system":
                continue
            role_name = "用户" if msg["role"] == "user" else "助手"
            content += f"【{role_name}】\n{msg['content']}\n\n"
        if content:
            st.download_button("下载为TXT", content, file_name="对话记录.txt")
        else:
            st.warning("暂无对话内容")

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

client = OpenAI(
    api_key=st.secrets["openai"]["api_key"],
    base_url="https://api.deepseek.com"
)

for msg in st.session_state.messages:
    if msg["role"] == "system":
        continue
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("请输入问题，例如：服务器内存报错怎么排查？")

if user_input:
    with st.chat_message("user"):
        st.markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("assistant"):
        with st.spinner("思考中..."):
            response = client.chat.completions.create(
                model="deepseek-chat",
                messages=st.session_state.messages
            )
            answer = response.choices[0].message.content
            st.markdown(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
