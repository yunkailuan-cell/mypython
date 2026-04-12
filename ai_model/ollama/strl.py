import streamlit as st
import ola
st.title('智能助手')
prompt = st.chat_input('请输入您问题: ')
if 'messages' not in st.session_state or prompt=='/clear':
    st.session_state['messages']=[]
    st.session_state['messages'].append(
        {'role': 'assistant', 'content': '欢迎访问黑马智能聊天助手, 您可以向我直接提问'})
for i in st.session_state['messages']:
    st.chat_message(i['role']).write(i['content'])
if prompt and prompt!='/clear':
    st.session_state['messages'].append({'role': 'user', 'content': prompt})
    st.chat_message('user').write(prompt)
    if not prompt.startswith('/'):
       with st.spinner("AI小助手正在思考中..."):
           result = ola.get_response(st.session_state['messages'][-10:])
       st.session_state['messages'].append({'role': 'assistant', 'content': result})
       st.chat_message('assistant').write(result)
    else:
        st.chat_message('assistant').write("请期待更多功能")

