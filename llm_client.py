from openai import OpenAI

def _get_client(api_key, base_url):
    """根据传入的 Key 和网址，动态连接大模型"""
    return OpenAI(api_key=api_key, base_url=base_url)

def summarize_paper(paper_text, api_key, base_url, model_name):
    """功能1：一键生成结构化速读卡片"""
    client = _get_client(api_key, base_url)
    system_prompt = """
    你是一个专业的学术论文速读助手。请根据用户提供的论文内容，用通俗易懂的中文生成一份结构化速读卡片，必须包含以下 4 个部分：
    1. **一句话总结**：用最简单的话说明这篇论文研究了什么。
    2. **核心痛点**：这篇论文想解决什么问题？
    3. **关键数据与结论**：列出 3 个最重要的发现，并在每条后面标注出处页码，例如 [Page 1]。
    4. **核心术语解释**：挑出 3 个专业名词，用大白话解释。
    """
    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"以下是论文全文：\n{paper_text}"}
        ],
        temperature=0.3
    )
    return response.choices[0].message.content

def ask_paper(paper_text, question, api_key, base_url, model_name):
    """功能2：带页码溯源的精准问答"""
    client = _get_client(api_key, base_url)
    system_prompt = """
    你是一个严谨的学术问答助手。请严格根据用户提供的论文内容回答问题。
    要求：
    1. 用清晰、易懂的中文回答。
    2. 每个关键结论或数据后面，必须标注它在论文中的出处页码，格式为 [Page X]。
    3. 如果论文里根本没提到这个问题，请直接回答“这篇论文中未提及相关内容”，绝对不要自己编造。
    """
    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"论文全文如下：\n{paper_text}\n\n我的问题是：{question}"}
        ],
        temperature=0.2
    )
    return response.choices[0].message.content

def generate_quiz(paper_text, api_key, base_url, model_name):
    """功能3：生成 3 道复习自测题"""
    client = _get_client(api_key, base_url)
    system_prompt = """
    你是一位大学助教。请根据用户提供的论文内容，出 3 道高质量的单项选择题，用来检验学生是否真正读懂了这篇论文。
    要求：
    1. 每道题包含题干和 A/B/C/D 四个选项。
    2. 在所有题目最后，统一给出【参考答案与解析】，并在解析中标注对应的论文页码 [Page X]。
    """
    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"以下是论文全文：\n{paper_text}"}
        ],
        temperature=0.4
    )
    return response.choices[0].message.content