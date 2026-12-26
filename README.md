# 📄 PaperLite：论文/课件极简速读助手

一个面向大学生的轻量级 PDF 论文与课程课件速读工具。无需部署复杂的本地向量数据库，直接利用大模型长上下文能力，实现**结构化速读、带页码溯源的精准问答、自动出题自测**以及 **Markdown 笔记一键导出**。

![运行效果预览](demo.png)

## ✨ 核心亮点
- **零门槛轻量架构**：告别繁琐的向量库配置，直接提取带 `[Page X]` 页码标记的全文，兼顾阅读连贯性与精准溯源。
- **结构化速读工作台**：上传 PDF 后一键生成“一句话总结 / 核心痛点 / 关键结论 / 术语表”，快速抓住文献重点。
- **学习闭环**：支持基于原文自动生成 3 道自测选择题，并将速读卡片、问答记录与自测题一键导出为 `.md` 笔记。
- **安全配置 (BYOK)**：支持在侧边栏自带 API Key（兼容所有 OpenAI 格式接口），保护个人密钥安全。

## 🛠️ 技术栈
- **PDF 解析**：PyMuPDF (`fitz`)
- **大模型调用**：OpenAI Python SDK（兼容 DeepSeek、Kimi、智谱等主流接口）
- **Web 界面**：Streamlit

## 🚀 本地运行步骤

1. **克隆项目到本地**
   ```bash
   git clone [https://github.com/你的GitHub用户名/paper-lite.git](https://github.com/haomouren233/paper-lite.git)
   cd paper-lite
