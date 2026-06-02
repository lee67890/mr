#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文本摘要工具使用示例
Text Summarizer Tool - Usage Examples
"""

from text_summarizer import TextSummarizer
import json


def example_1_basic_usage():
    """示例1: 基本使用"""
    print("\n" + "="*60)
    print("示例1: 基本使用")
    print("="*60)
    
    # 创建摘要生成器
    summarizer = TextSummarizer()
    
    # 示例文本
    text = """
    人工智能（AI）是计算机科学的一个分支，它企图了解智能的实质。
    AI是包括十分广泛的科学，它甚至包括机器人学。
    但是从另一个角度看，新哲学也可以认为是人工智能学的一部分。
    因为这一领域的探讨了用机器来模仿人类智能这样一个根本课题。
    人工智能是一门极富挑战性的科学。
    从事这项工作的人必须懂得计算机知识，心理学和哲学。
    AI是包括语言识别、图像识别、自然语言处理和机器翻译等技术。
    """
    
    # 生成摘要
    summary = summarizer.summarize(text, max_length=100, min_length=50)
    print(f"原文:\n{text.strip()}")
    print(f"\n摘要:\n{summary}")
    
    # 提取关键词
    keywords = summarizer.extract_keywords(text, topk=5)
    print(f"\n关键词: {', '.join(keywords)}")


def example_2_process_pdf():
    """示例2: 处理PDF文件"""
    print("\n" + "="*60)
    print("示例2: 处理PDF文件")
    print("="*60)
    
    summarizer = TextSummarizer()
    
    # 处理PDF文件
    try:
        result = summarizer.process_file(
            "sample.pdf",
            output_path="output/pdf_summary.json",
            max_length=150,
            min_length=50
        )
        
        print(f"文件处理完成!")
        print(f"原文长度: {result['original_length']} 字符")
        print(f"摘要长度: {result['summary_length']} 字符")
        print(f"压缩比: {result['compression_ratio']}")
        
    except FileNotFoundError:
        print("PDF文件不存在，请确保 sample.pdf 在当前目录")


def example_3_process_docx():
    """示例3: 处理Word文件"""
    print("\n" + "="*60)
    print("示例3: 处理Word文件")
    print("="*60)
    
    summarizer = TextSummarizer()
    
    # 处理Word文件
    try:
        result = summarizer.process_file(
            "sample.docx",
            output_path="output/docx_summary.txt",
            max_length=150,
            min_length=50
        )
        
        print(f"文件处理完成!")
        print(f"原文长度: {result['original_length']} 字符")
        print(f"摘要长度: {result['summary_length']} 字符")
        print(f"压缩比: {result['compression_ratio']}")
        
    except FileNotFoundError:
        print("Word文件不存在，请确保 sample.docx 在当前目录")


def example_4_batch_processing():
    """示例4: 批量处理多个文件"""
    print("\n" + "="*60)
    print("示例4: 批量处理多个文件")
    print("="*60)
    
    summarizer = TextSummarizer()
    
    files = [
        "document1.pdf",
        "document2.docx",
        "document3.txt"
    ]
    
    results = []
    
    for file_path in files:
        try:
            result = summarizer.process_file(
                file_path,
                max_length=150,
                min_length=50
            )
            results.append(result)
            print(f"✓ {file_path} 处理完成")
            
        except FileNotFoundError:
            print(f"✗ {file_path} 不存在，跳过")
        except Exception as e:
            print(f"✗ {file_path} 处理失败: {str(e)}")
    
    # 保存所有结果
    if results:
        with open("output/batch_results.json", "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
        print(f"\n批量处理完成! 共处理 {len(results)} 个文件")
        print(f"结果已保存到 output/batch_results.json")


def example_5_custom_parameters():
    """示例5: 自定义参数"""
    print("\n" + "="*60)
    print("示例5: 自定义参数")
    print("="*60)
    
    # 使用GPU加速（如果可用）
    summarizer = TextSummarizer(device=0)  # 使用GPU 0
    
    text = """
    深度学习是机器学习的一个分支，它基于人工神经网络。
    神经网络由多层相互连接的节点组成，每个节点执行简单的数学运算。
    通过训练，这些网络可以学习复杂的模式和关系。
    深度学习已经在图像识别、自然语言处理和语音识别等领域取得了突破性进展。
    """
    
    # 尝试不同的摘要长度
    print("不同长度的摘要:")
    for max_len in [50, 100, 150, 200]:
        summary = summarizer.summarize(text, max_length=max_len, min_length=30)
        print(f"\n【最大长度{max_len}】\n{summary}")


def example_6_advanced_analysis():
    """示例6: 高级分析"""
    print("\n" + "="*60)
    print("示例6: 高级分析")
    print("="*60)
    
    summarizer = TextSummarizer()
    
    text = """
    云计算是一种计算模型，它将计算资源（如服务器、存储和带宽）作为服务提供给用户。
    用户可以根据需要动态地访问这些资源，而不需要投资购买和维护物理硬件。
    云计算的主要优势包括成本效益、灵活性和可扩展性。
    主要的云服务提供商包括Amazon AWS、Microsoft Azure和Google Cloud。
    """
    
    # 语言检测
    is_chinese = summarizer.is_chinese(text)
    print(f"语言: {'中文' if is_chinese else '英文'}")
    
    # 文本分析
    print(f"文本长度: {len(text)} 字符")
    sentences = summarizer._split_sentences(text)
    print(f"句子数: {len(sentences)}")
    
    # 生成多个长度的摘要
    print("\n不同长度的摘要对比:")
    for max_len in [80, 120, 150]:
        summary = summarizer.summarize(text, max_length=max_len, min_length=40)
        print(f"长度{max_len}: {summary[:60]}...")
    
    # 提取不同数量的关键词
    print("\n不同数量的关键词:")
    for topk in [5, 10, 15]:
        keywords = summarizer.extract_keywords(text, topk=topk)
        print(f"Top {topk}: {', '.join(keywords)}")


if __name__ == "__main__":
    print("文本摘要工具 - 使用示例")
    print("="*60)
    
    # 运行示例 1
    try:
        example_1_basic_usage()
    except Exception as e:
        print(f"示例1失败: {str(e)}")
    
    # 运行示例 2 (需要 sample.pdf)
    try:
        example_2_process_pdf()
    except Exception as e:
        print(f"示例2失败: {str(e)}")
    
    # 运行示例 3 (需要 sample.docx)
    try:
        example_3_process_docx()
    except Exception as e:
        print(f"示例3失败: {str(e)}")
    
    # 运行示例 4 (需要多个文件)
    try:
        example_4_batch_processing()
    except Exception as e:
        print(f"示例4失败: {str(e)}")
    
    # 运行示例 5
    try:
        example_5_custom_parameters()
    except Exception as e:
        print(f"示例5失败: {str(e)}")
    
    # 运行示例 6
    try:
        example_6_advanced_analysis()
    except Exception as e:
        print(f"示例6失败: {str(e)}")
    
    print("\n" + "="*60)
    print("所有示例运行完成!")
    print("="*60)
