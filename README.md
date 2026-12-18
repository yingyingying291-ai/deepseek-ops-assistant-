\# 服务器运维知识问答助手



基于 DeepSeek 大模型的 IDC 运维智能问答工具。



\## 功能

\- 调用 DeepSeek API 实现多轮对话，支持上下文记忆

\- Streamlit 搭建交互界面，侧边栏可动态配置系统提示词

\- 支持一键清空会话、导出对话记录为 TXT

\- 通过 secrets.toml 管理 API 密钥，避免硬编码泄露



\## 快速开始

pip install -r requirements.txt

streamlit run app.py



\## 技术栈

Python / Streamlit / DeepSeek API



## 界面预览
![界面截图](screenshot.png)




