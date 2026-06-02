#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文本摘要工具 - 支持Word和PDF文件的生成式文本摘要
Text Summarizer Tool - Generative text summarization for Word and PDF files
"""

import os
import sys
import argparse
import json
from pathlib import Path
from typing import Dict, List, Tuple

try:
    from docx import Document
except ImportError:
    print("请先安装 python-docx: pip install python-docx")
    sys.exit(1)

try:
    import PyPDF2
except ImportError:
    print("请先安装 PyPDF2: pip install PyPDF2")
    sys.exit(1)

try:
    from transformers import pipeline
except ImportError:
    print("请先安装 transformers: pip install transformers torch")
    sys.exit(1)

try:
    import jieba
    from jieba import analyse
except ImportError:
    print("请先安装 jieba: pip install jieba")
    sys.exit(1)


class TextSummarizer:
    """文本摘要生成器"""
    
    def __init__(self, model_name: str = "facebook/bart-large-cnn", device: int = -1):
        """
        初始化摘要生成器
        
        Args:
            model_name: 使用的模型名称
            device: GPU设备ID (-1表示使用CPU)
        """
        self.device = device
        print(f"正在加载模型 {model_name}...")
        self.summarizer = pipeline("summarization", model=model_name, device=device)
        print("模型加载完成！")
    
    def extract_text_from_docx(self, file_path: str) -> str:
        """从Word文件提取文本"""
        try:
            doc = Document(file_path)
            text = "\n".join([para.text for para in doc.paragraphs if para.text.strip()])
            return text
        except Exception as e:
            raise Exception(f"读取Word文件失败: {str(e)}")
    
    def extract_text_from_pdf(self, file_path: str) -> str:
        """从PDF文件提取文本"""
        try:
            text = ""
            with open(file_path, 'rb') as file:
                reader = PyPDF2.PdfReader(file)
                for page in reader.pages:
                    text += page.extract_text() + "\n"
            return text
        except Exception as e:
            raise Exception(f"读取PDF文件失败: {str(e)}")
    
    def extract_text(self, file_path: str) -> str:
        """根据文件类型提取文本"""
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"文件不存在: {file_path}")
        
        suffix = file_path.suffix.lower()
        
        if suffix == '.docx':
            return self.extract_text_from_docx(str(file_path))
        elif suffix == '.pdf':
            return self.extract_text_from_pdf(str(file_path))
        elif suffix == '.txt':
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        else:
            raise ValueError(f"不支持的文件格式: {suffix}")
    
    def is_chinese(self, text: str) -> bool:
        """判断文本是否为中文"""
        chinese_count = sum(1 for char in text if '\u4e00' <= char <= '\u9fff')
        return chinese_count > len(text) * 0.3
    
    def summarize(self, text: str, max_length: int = 150, min_length: int = 50) -> str:
        """
        生成文本摘要
        
        Args:
            text: 要摘要的文本
            max_length: 摘要最大长度
            min_length: 摘要最小长度
        
        Returns:
            摘要文本
        """
        # 清理文本
        text = text.strip()
        if not text:
            return "文本为空，无法生成摘要"
        
        # 分句处理
        sentences = self._split_sentences(text)
        
        if len(sentences) < 3:
            return text
        
        # 合并句子以满足模型输入要求（通常需要至少50个tokens）
        combined_text = " ".join(sentences)
        
        try:
            # 调用摘要模型
            summary = self.summarizer(combined_text, max_length=max_length, 
                                     min_length=min_length, do_sample=False)
            return summary[0]['summary_text']
        except Exception as e:
            print(f"摘要生成出错: {str(e)}")
            return self._fallback_summary(sentences, num_sentences=3)
    
    def _split_sentences(self, text: str) -> List[str]:
        """分句"""
        if self.is_chinese(text):
            # 中文分句
            sentences = text.replace('！', '。').replace('？', '。').split('。')
        else:
            # 英文分句
            sentences = text.replace('!', '.').replace('?', '.').split('.')
        
        return [s.strip() for s in sentences if s.strip()]
    
    def _fallback_summary(self, sentences: List[str], num_sentences: int = 3) -> str:
        """简单的备选摘要方法"""
        return " ".join(sentences[:num_sentences])
    
    def extract_keywords(self, text: str, topk: int = 10) -> List[str]:
        """
        提取关键词
        
        Args:
            text: 要提取关键词的文本
            topk: 提取的关键词数量
        
        Returns:
            关键词列表
        """
        try:
            if self.is_chinese(text):
                keywords = analyse.extract_tags(text, topk=topk, withWeight=False)
            else:
                # 英文关键词提取（简单方法）
                words = text.lower().split()
                from collections import Counter
                keywords = [word for word, _ in Counter(words).most_common(topk)]
            return keywords
        except Exception as e:
            print(f"关键词提取出错: {str(e)}")
            return []
    
    def process_file(self, file_path: str, output_path: str = None, 
                    max_length: int = 150, min_length: int = 50) -> Dict:
        """
        处理文件并生成摘要
        
        Args:
            file_path: 输入文件路径
            output_path: 输出文件路径（可选）
            max_length: 摘要最大长度
            min_length: 摘要最小长度
        
        Returns:
            包含原文、摘要、关键词的字典
        """
        print(f"\n正在处理文件: {file_path}")
        
        # 提取文本
        text = self.extract_text(file_path)
        print(f"文本长度: {len(text)} 字符")
        
        # 生成摘要
        print("正在生成摘要...")
        summary = self.summarize(text, max_length=max_length, min_length=min_length)
        print(f"摘要长度: {len(summary)} 字符")
        
        # 提取关键词
        print("正在提取关键词...")
        keywords = self.extract_keywords(text, topk=10)
        
        result = {
            "file": str(file_path),
            "original_length": len(text),
            "summary_length": len(summary),
            "compression_ratio": f"{(len(summary) / len(text) * 100):.2f}%",
            "original_text": text[:200] + "..." if len(text) > 200 else text,
            "summary": summary,
            "keywords": keywords
        }
        
        # 保存结果
        if output_path:
            self._save_results(result, output_path)
        
        return result
    
    def _save_results(self, result: Dict, output_path: str):
        """保存结果到文件"""
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        if output_path.suffix == '.json':
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(result, f, ensure_ascii=False, indent=2)
        else:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(f"文件: {result['file']}\n")
                f.write(f"原文长度: {result['original_length']} 字符\n")
                f.write(f"摘要长度: {result['summary_length']} 字符\n")
                f.write(f"压缩比: {result['compression_ratio']}\n")
                f.write(f"\n原文预览:\n{result['original_text']}\n")
                f.write(f"\n摘要:\n{result['summary']}\n")
                f.write(f"\n关键词: {', '.join(result['keywords'])}\n")
        
        print(f"结果已保存到: {output_path}")


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="文本摘要工具 - 支持Word、PDF和TXT文件",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python text_summarizer.py document.pdf
  python text_summarizer.py document.docx -o summary.txt
  python text_summarizer.py document.pdf -o summary.json --max-length 200
        """
    )
    
    parser.add_argument("input", help="输入文件路径 (.pdf, .docx, .txt)")
    parser.add_argument("-o", "--output", help="输出文件路径 (可选，默认不保存)")
    parser.add_argument("--max-length", type=int, default=150, help="摘要最大长度 (默认: 150)")
    parser.add_argument("--min-length", type=int, default=50, help="摘要最小长度 (默认: 50)")
    parser.add_argument("--cpu", action="store_true", help="使用CPU (默认)")
    parser.add_argument("--gpu", type=int, metavar="DEVICE_ID", help="使用GPU (指定设备ID)")
    
    args = parser.parse_args()
    
    # 确定设备
    device = args.gpu if args.gpu is not None else -1
    
    try:
        # 创建摘要生成器
        summarizer = TextSummarizer(device=device)
        
        # 处理文件
        result = summarizer.process_file(
            args.input,
            output_path=args.output,
            max_length=args.max_length,
            min_length=args.min_length
        )
        
        # 打印结果
        print("\n" + "="*60)
        print("摘要结果:")
        print("="*60)
        print(f"文件: {result['file']}")
        print(f"原文长度: {result['original_length']} 字符")
        print(f"摘要长度: {result['summary_length']} 字符")
        print(f"压缩比: {result['compression_ratio']}")
        print(f"\n【摘要】\n{result['summary']}")
        print(f"\n【关键词】\n{', '.join(result['keywords'])}")
        print("="*60)
        
    except Exception as e:
        print(f"错误: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()