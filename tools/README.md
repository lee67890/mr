## 文本摘要工具 (Text Summarizer)

一个强大的AI驱动的文本摘要工具，支持 Word、PDF 和 TXT 文件格式。使用生成式模型自动生成高质量文本摘要。

### 功能特性

✨ **核心功能**
- 📄 支持多种文件格式：Word (.docx)、PDF (.pdf)、纯文本 (.txt)
- 🤖 生成式摘要：使用预训练的Transformer模型生成自然流畅的摘要
- 🏷️ 关键词提取：自动提取文本中的关键词
- 📊 智能分析：计算压缩比和文本统计
- 🌐 多语言支持：中文和英文
- 💾 多种输出格式：JSON 和纯文本

### 安装

#### 1. 克隆仓库或进入项目目录

```bash
cd tools
```

#### 2. 安装依赖

```bash
pip install -r requirements.txt
```

或者手动安装：

```bash
pip install python-docx PyPDF2 transformers torch jieba
```

**注意**：第一次运行时，模型会自动下载（约1.6GB），请确保有足够的磁盘空间和网络连接。

### 使用方法

#### 基本用法

```bash
python text_summarizer.py <input_file>
```

**示例**：
```bash
# 处理PDF文件
python text_summarizer.py document.pdf

# 处理Word文件
python text_summarizer.py report.docx

# 处理TXT文件
python text_summarizer.py article.txt
```

#### 高级用法

```bash
python text_summarizer.py <input_file> [选项]
```

**选项**：
- `-o, --output <path>`: 指定输出文件路径（JSON或TXT格式）
- `--max-length <num>`: 设置摘要最大长度，默认150
- `--min-length <num>`: 设置摘要最小长度，默认50
- `--cpu`: 使用CPU处理（默认）
- `--gpu <device_id>`: 使用指定ID的GPU加速处理

**示例**：

```bash
# 将摘要保存为JSON文件
python text_summarizer.py document.pdf -o summary.json

# 将摘要保存为纯文本文件
python text_summarizer.py report.docx -o summary.txt

# 设置自定义摘要长度
python text_summarizer.py article.pdf --max-length 200 --min-length 100

# 使用GPU加速（假设使用GPU 0）
python text_summarizer.py large_document.pdf --gpu 0 -o summary.json
```

### 输出示例

#### 控制台输出
```
============================================================
摘要结果:
============================================================
文件: document.pdf
原文长度: 5432 字符
摘要长度: 156 字符
压缩比: 2.87%

【摘要】
该文档讨论了人工智能在现代社会中的应用。AI技术正在改变...

【关键词】
人工智能, 机器学习, 深度学习, 神经网络, 自然语言处理, ...
============================================================
```

#### JSON输出 (`summary.json`)
```json
{
  "file": "document.pdf",
  "original_length": 5432,
  "summary_length": 156,
  "compression_ratio": "2.87%",
  "original_text": "该文档讨论了人工智能...",
  "summary": "该文档讨论了人工智能在现代社会中的应用...",
  "keywords": ["人工智能", "机器学习", "深度学习", ...]
}
```

#### TXT输出 (`summary.txt`)
```
文件: document.pdf
原文长度: 5432 字符
摘要长度: 156 字符
压缩比: 2.87%

原文预览:
该文档讨论了人工智能在现代社会中的应用。AI技术正在改变...

摘要:
该文档讨论了人工智能在现代社会中的应用。AI技术正在改变各个行业...

关键词: 人工智能, 机器学习, 深度学习, 神经网络, 自然语言处理
```

### 工作原理

1. **文本提取**：从输入文件中提取文本内容
2. **语言检测**：自动检测文本是中文还是英文
3. **文本预处理**：清理和格式化文本
4. **摘要生成**：使用预训练的BART模型生成摘要
5. **关键词提取**：使用TF-IDF或jieba算法提取关键词
6. **结果输出**：以指定格式保存结果

### 性能指标

| 指标 | 值 |
|------|-----|
| 支持最大文件大小 | 无限制（受内存限制）|
| 摘要生成速度 | ~10-100秒/千字（CPU）|
| 摘要生成速度 | ~2-10秒/千字（GPU）|
| 关键词提取速度 | ~1-5秒/千字|
| 模型大小 | ~1.6GB |

### 系统要求

- **Python**: 3.8 或以上
- **内存**: 最少8GB（推荐16GB）
- **磁盘**: 最少2GB（用于模型存储）
- **网络**: 第一次运行需要下载模型

### 故障排除

#### 1. 模型下载失败
```
解决方案: 检查网络连接，或手动指定模型缓存目录
export HF_HOME=/path/to/cache
```

#### 2. 内存不足
```
解决方案: 
- 关闭其他应用
- 使用更小的模型
- 分割大文件为多个较小文件
```

#### 3. PDF提取乱码
```
解决方案: 
- 确保PDF文件有效
- 尝试使用其他PDF工具验证文件
```

### 扩展和自定义

可以扩展工具以支持更多功能：

```python
from text_summarizer import TextSummarizer

# 创建实例
summarizer = TextSummarizer()

# 自定义处理
text = summarizer.extract_text("document.pdf")
summary = summarizer.summarize(text, max_length=200)
keywords = summarizer.extract_keywords(text, topk=15)

print(f"摘要: {summary}")
print(f"关键词: {keywords}")
```

### 许可证

MIT License

### 贡献

欢迎提交Issue和Pull Request！

### 更新日志

#### v1.0.0 (2024)
- ✨ 初始版本发布
- 🎯 支持Word、PDF和TXT文件
- 🤖 集成BART模型用于生成式摘要
- 🏷️ 添加关键词提取功能
