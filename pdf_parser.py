import fitz  # 导入处理 PDF 的工具包

def extract_text_with_pages(pdf_path):
    """读取 PDF，并在每一页开头加上 [Page X] 标记"""
    doc = fitz.open(pdf_path)
    full_text = ""
    
    # 一页一页遍历，并从第 1 页开始编号
    for page_num, page in enumerate(doc, start=1):
        text = page.get_text("text")  # 提取这一页的纯文字
        full_text += f"\n--- [Page {page_num}] ---\n{text}"
        
    doc.close()
    return full_text

# 直接运行这个文件时，测试读取 test.pdf
if __name__ == "__main__":
    result = extract_text_with_pages("test.pdf")
    print("成功提取文字！前 500 字预览如下：")
    print(result[:500])