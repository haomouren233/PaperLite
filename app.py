import os
import streamlit as st
from dotenv import load_dotenv
from pdf_parser import extract_text_with_pages
from llm_client import summarize_paper, ask_paper, generate_quiz

# 加载本地 .env（如果存在的话，方便你自己本地使用）
load_dotenv()

st.set_page_config(page_title="PaperLite - 论文极简速读助手", page_icon="📄", layout="wide")
st.title("📄 PaperLite：论文/课件极简速读助手")
st.caption("上传 PDF，即可获得结构化速读、带页码溯源的精准问答与复习自测题。")

# 左侧边栏：模型配置 + 上传文件 + 导出笔记
with st.sidebar:
    st.header("🔑 模型配置 (BYOK)")
    api_key = st.text_input("API Key", value=os.getenv("OPENAI_API_KEY", ""), type="password", placeholder="请输入你的 API Key")
    base_url = st.text_input("Base URL", value=os.getenv("OPENAI_BASE_URL", "https://api.deepseek.com"))
    model_name = st.text_input("模型名称", value=os.getenv("MODEL_NAME", "deepseek-chat"))
    
    st.divider()
    st.header("📂 上传文档")
    uploaded_file = st.file_uploader("请选择文字版 PDF 文件", type=["pdf"])
    
    st.divider()
    st.header("💾 导出学习笔记")

# 处理上传的 PDF
if uploaded_file is not None:
    if st.session_state.get("current_file") != uploaded_file.name:
        with st.spinner("正在解析 PDF 文字，请稍候..."):
            temp_path = "temp_upload.pdf"
            with open(temp_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            paper_text = extract_text_with_pages(temp_path)
            os.remove(temp_path)
            
            st.session_state["current_file"] = uploaded_file.name
            st.session_state["paper_text"] = paper_text
            st.session_state["summary"] = ""
            st.session_state["quiz"] = ""
            st.session_state["qa_history"] = []

    paper_text = st.session_state["paper_text"]

    if len(paper_text.strip()) < 50:
        st.error("⚠️ 未能从该 PDF 中提取到足够文字，它可能是扫描图片版 PDF，请换一份文字版 PDF 试试。")
    elif not api_key:
        st.warning("👈 请先在左侧边栏填入你自己的 API Key，才能调用大模型哦！")
    else:
        st.success(f"✅ 已成功加载：**{uploaded_file.name}**（共提取 {len(paper_text)} 个字符）")

        tab1, tab2, tab3 = st.tabs(["⚡ 一键速读卡片", "🔍 带溯源问答", "📝 复习自测题"])

        with tab1:
            if st.button("✨ 生成结构化速读卡片", type="primary"):
                with st.spinner("大模型正在通读全文并提炼重点..."):
                    st.session_state["summary"] = summarize_paper(paper_text, api_key, base_url, model_name)
            if st.session_state["summary"]:
                st.markdown(st.session_state["summary"])

        with tab2:
            question = st.text_input("针对这篇论文提问：", placeholder="例如：这篇论文的核心结论是什么？")
            if st.button("🚀 提交问题"):
                if question.strip():
                    with st.spinner("正在翻找原文并核对页码..."):
                        answer = ask_paper(paper_text, question, api_key, base_url, model_name)
                        st.session_state["qa_history"].append((question, answer))
                else:
                    st.warning("请先输入你的问题哦！")
            for q, a in reversed(st.session_state["qa_history"]):
                st.markdown(f"**🙋 问：{q}**")
                st.markdown(a)
                st.divider()

        with tab3:
            if st.button("🎯 生成 3 道自测选择题"):
                with st.spinner("助教正在出题中..."):
                    st.session_state["quiz"] = generate_quiz(paper_text, api_key, base_url, model_name)
            if st.session_state["quiz"]:
                st.markdown(st.session_state["quiz"])

        with st.sidebar:
            if st.session_state["summary"] or st.session_state["qa_history"] or st.session_state["quiz"]:
                md_content = f"# {uploaded_file.name} 学习笔记\n\n"
                if st.session_state["summary"]:
                    md_content += f"## ⚡ 速读卡片\n{st.session_state['summary']}\n\n"
                if st.session_state["qa_history"]:
                    md_content += "## 🔍 问答记录\n"
                    for q, a in st.session_state["qa_history"]:
                        md_content += f"**问：{q}**\n\n{a}\n\n---\n\n"
                if st.session_state["quiz"]:
                    md_content += f"## 📝 复习自测题\n{st.session_state['quiz']}\n"

                st.download_button(
                    label="📥 下载 Markdown 笔记 (.md)",
                    data=md_content,
                    file_name=f"{uploaded_file.name}_笔记.md",
                    mime="text/markdown"
                )
            else:
                st.info("生成速读卡片、问答或自测题后，这里会出现下载按钮。")
else:
    st.info("👈 请先在左侧边栏上传一份 PDF 论文或课件开始体验！")