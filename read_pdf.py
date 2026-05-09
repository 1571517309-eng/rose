"""
Python PDF 读取示例
使用 pdfplumber 库读取 PDF 文件内容
安装依赖: pip install -r requirements.txt
"""

import pdfplumber
import sys
import os


def read_pdf(pdf_path: str):
    """读取 PDF 文件并打印内容"""

    # 检查文件是否存在
    if not os.path.exists(pdf_path):
        print(f"❌ 文件不存在: {pdf_path}")
        return

    # 检查是否是 PDF 文件
    if not pdf_path.lower().endswith(".pdf"):
        print(f"❌ 请提供 .pdf 格式的文件")
        return

    print(f"📄 正在读取: {pdf_path}\n")
    print("=" * 50)

    with pdfplumber.open(pdf_path) as pdf:
        total_pages = len(pdf.pages)
        print(f"📑 总页数: {total_pages}\n")

        for i, page in enumerate(pdf.pages, start=1):
            print(f"--- 第 {i} 页 ---")
            text = page.extract_text()

            if text:
                print(text)
            else:
                print("（此页无可提取的文字）")

            print()

    print("=" * 50)
    print("✅ 读取完成！")


def read_pdf_to_string(pdf_path: str) -> str:
    """读取 PDF 文件，返回全部文字内容字符串"""
    all_text = []

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                all_text.append(text)

    return "\n".join(all_text)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python read_pdf.py <PDF文件路径>")
        print("示例: python read_pdf.py example.pdf")
        sys.exit(1)

    pdf_file = sys.argv[1]
    read_pdf(pdf_file)
