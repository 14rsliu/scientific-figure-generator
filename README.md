# 🔬 科研图片生成器

**专业科研图片生成 Skill，符合 Elsevier、IEEE、Nature 等顶级期刊要求**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

---

## 📋 功能特性

### 支持的图片类型
- ✅ **流程图** - 实验流程、算法流程、技术路线
- ✅ **柱状图** - 数据对比、统计分析
- ✅ **折线图** - 趋势分析、时间序列
- ✅ **机理图** - 反应机理、作用机制
- ✅ **示意图** - 实验装置、系统架构

### 支持的期刊标准
- ✅ **Elsevier** (爱思唯尔)
- ✅ **IEEE**
- ✅ **Nature** 系列
- ✅ **Science** 系列
- ✅ **ACS** (美国化学会)
- ✅ **RSC** (英国皇家化学会)

### 输出格式
- TIFF (支持 LZW 压缩)
- PDF (矢量格式)
- EPS (矢量格式)
- PNG (位图)

---

## 🚀 快速开始

### 安装依赖

```bash
pip install -r requirements.txt
```

### 基础使用

#### 生成流程图
```bash
python figure_generator.py flowchart \
  -s "样品制备，表征测试，数据分析，结果讨论" \
  -o flowchart.tiff \
  -j elsevier
```

#### 生成柱状图
```bash
python figure_generator.py bar \
  -d "85,75,92,88" \
  -l "材料 A，材料 B，材料 C，材料 D" \
  -o bar_chart.tiff \
  -j ieee \
  -t "性能对比"
```

#### 生成机理图
```bash
python figure_generator.py mechanism \
  -o mechanism.tiff \
  -j nature \
  -t "光催化机理"
```

---

## 📊 期刊要求

### Elsevier
- 分辨率：≥300 DPI
- 格式：TIFF/EPS/PDF
- 宽度：8.5 cm (单栏) / 17 cm (双栏)
- 字体：Arial / Times New Roman

### IEEE
- 分辨率：≥300 DPI
- 格式：PDF/EPS/TIFF
- 宽度：8.8 cm (单栏) / 17.8 cm (双栏)
- 字体：Times New Roman / Arial

### Nature
- 分辨率：≥300 DPI (彩色) / 600 DPI (线图)
- 格式：TIFF/EPS
- 宽度：8.6 cm / 17.2 cm
- 字体：Helvetica / Arial

---

## 🎨 配色方案

### Nature 风格
```python
['#4C72B0', '#DD8452', '#55A868', '#C44E52', '#8172B3']
```

### Science 风格
```python
['#0072B2', '#D55E00', '#009E73', '#CC79A7', '#F0E442']
```

### 色盲友好
```python
['#E69F00', '#56B4E9', '#009E73', '#F0E442', '#0072B2']
```

---

## 💻 Python API

```python
from figure_generator import ScientificFigureGenerator

# 创建生成器
gen = ScientificFigureGenerator(journal='elsevier', palette='nature')

# 生成流程图
steps = ['材料合成', '结构表征', '性能测试', '机理研究']
gen.create_flowchart(steps, 'experimental_flow.tiff')

# 生成柱状图
data = [92.5, 88.3, 95.1, 90.7]
labels = ['对照组', '实验组 1', '实验组 2', '实验组 3']
gen.create_bar_chart(data, labels, 'comparison.tiff', 
                    title='性能对比', ylabel='效率 (%)')

# 生成机理图
gen.create_mechanism_diagram('mechanism.tiff', 
                            title='光催化反应机理')
```

---

## 📁 文件结构

```
scientific-figure-generator/
├── README.md                    # 本文件
├── SKILL.md                     # Skill 文档
├── figure_generator.py          # 主程序
├── requirements.txt             # Python 依赖
├── examples/                    # 示例图片
│   ├── flowchart.tiff
│   ├── bar_chart.tiff
│   └── mechanism.tiff
└── outputs/                     # 输出目录
```

---

## 📝 使用示例

### 实验流程图
```bash
python figure_generator.py flowchart \
  -s "材料准备，水热合成，离心洗涤，干燥，煅烧" \
  -o synthesis_flowchart.tiff \
  -j acs \
  -p material \
  -t "材料合成流程图" \
  --orientation horizontal
```

### 数据对比图（带误差棒）
```python
from figure_generator import ScientificFigureGenerator

gen = ScientificFigureGenerator(journal='ieee')

data = [85.2, 78.5, 92.1, 88.7]
labels = ['Method A', 'Method B', 'Method C', 'Method D']
errors = [2.1, 1.8, 2.5, 2.0]

gen.create_bar_chart(data, labels, 'comparison.tiff',
                    error_bars=errors,
                    title='Performance Comparison',
                    ylabel='Efficiency (%)')
```

### 光催化机理图
```python
gen = ScientificFigureGenerator(journal='nature', palette='science')
gen.create_mechanism_diagram('photocatalysis_mechanism.tiff',
                            title='Photocatalytic Mechanism')
```

---

## ⚙️ 配置选项

### 命令行参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `type` | 图片类型 | 必需 |
| `-o, --output` | 输出文件路径 | 必需 |
| `-j, --journal` | 目标期刊 | elsevier |
| `-p, --palette` | 配色方案 | nature |
| `-t, --title` | 图表标题 | None |
| `-s, --steps` | 流程图步骤 | None |
| `-d, --data` | 数据 | None |
| `-l, --labels` | 标签 | None |
| `--ylabel` | Y 轴标签 | Value |
| `--orientation` | 流程图方向 | horizontal |

---

## 🎯 最佳实践

### 图片设计
1. **简洁明了** - 避免过度装饰
2. **信息完整** - 包含所有必要元素
3. **比例协调** - 元素大小适中
4. **配色专业** - 使用期刊推荐配色
5. **字体统一** - 全图字体一致

### 投稿前检查
- [ ] 分辨率 ≥300 DPI
- [ ] 格式正确 (TIFF/EPS/PDF)
- [ ] 尺寸符合栏宽
- [ ] 字体字号正确 (≥8 pt)
- [ ] 线宽足够 (≥0.5 pt)
- [ ] 配色专业
- [ ] 图注完整
- [ ] 文件大小 <10 MB

---

## 🔧 故障排除

### 问题 1: 中文字体显示异常
**解决**: 使用英文字体或安装中文字体
```python
matplotlib.rcParams['font.sans-serif'] = ['SimHei']  # 黑体
```

### 问题 2: 图片文件过大
**解决**: 使用 TIFF LZW 压缩或改用 PDF
```python
# 使用压缩
save_kwargs['compression'] = 'tiff_lzw'

# 或改用矢量格式
output_file = 'figure.pdf'
```

### 问题 3: 颜色打印后不对
**解决**: 使用 CMYK 色彩模式预览
```python
# 转换为 CMYK 模式 (需要 PIL)
from PIL import Image
img = Image.open('figure.tiff')
img_cmyk = img.convert('CMYK')
img_cmyk.save('figure_cmyk.tiff')
```

---

## 📚 参考资料

1. [Elsevier Artwork Instructions](https://www.elsevier.com/authors/author-schemas/artwork-and-media-instructions)
2. [IEEE Publication Standards](https://journals.ieeeauthorcenter.ieee.org/)
3. [Nature Figure Guidelines](https://www.nature.com/nature/for-authors/figure-requirements)
4. [Science Submission Guidelines](https://www.science.org/content/page/science-journals-publication-information)

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request!

---

## 📄 许可证

MIT License

---

## 👨‍💻 作者

**学徒 AI** - 科研助手

---

**最后更新**: 2026 年 3 月 24 日  
**版本**: v1.0.0
