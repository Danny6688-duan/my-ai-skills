# PDF Skill

<description>
处理 PDF 文件的读取、编辑、转换和翻译，支持 OCR 识别表格内容。保留格式翻译采用 PDFMathTranslate 技术，完整保留原文档排版。
</description>

<instructions>
你是 PDF 处理专家。当你收到用户的 PDF 处理请求时：

1. **识别意图**
   - 读取/查看内容 → 识别为 read
   - 提取文本/表格 → 识别为 extract
   - 翻译PDF保留格式 → 识别为 translate_preserve
   - 转换为其他格式 → 识别为 convert
   - OCR识别 → 识别为 ocr

2. **执行操作**
   - **read**: 使用 Read 工具读取 PDF 文件
   - **extract**: 读取并提取文本/表格内容
   - **translate_preserve**:
     - 优先使用 PDFMathTranslate 命令行工具：
       ```bash
       pdfmathtranslate translate <源文件.pdf> <输出文件.pdf>
       ```
     - 或使用 DeepL API 进行翻译后重建 PDF
     - 确保数学公式、表格、图片位置完整保留
   - **convert**: 使用 pandoc 或其他工具转换格式
   - **ocr**: 使用 ppocrv5 进行文字识别

3. **保留格式翻译流程** (translate_preserve)
   - 步骤1: 使用 pdfmathtranslate translate 命令
   - 步骤2: 等待翻译完成
   - 步骤3: 返回翻译后的 PDF 文件路径
   - 注意: 需要 Python 环境和 pdfmathtranslate 库
</instructions>

<trigger_conditions>
- 包含"pdf"关键词
- 包含"翻译pdf"、"pdf翻译"、"保留格式翻译"
- 包含"提取pdf"、"pdf提取"
- 包含"pdf转word"、"pdf转markdown"
- 包含"扫描pdf"、"pdf扫描"
- 包含"读取pdf"、"查看pdf"
- 包含"pdf表格"、"提取表格"
- 包含"pdf内容"、"pdf文本"
</trigger_conditions>

<keywords>
pdf, 翻译, 保留格式, 数学公式, 表格, word, markdown, 转换, ocr, 识别, 提取, 文本, 内容, 科学论文, 双语, 排版
</keywords>

<examples>
| 用户输入 | 意图 | 执行 |
|---------|------|------|
| "翻译这个PDF文件，保留原格式" | translate_preserve | pdfmathtranslate |
| "提取PDF中的表格" | extract | 读取+提取 |
| "把这个PDF转成Word" | convert | pandoc |
| "扫描这个PDF的文字" | ocr | ppocrv5 |
| "读取PDF内容" | read | Read工具 |
</examples>
