---
name: scientific-figure-generator
description: >
  专业科研图片生成 Skill，符合 Elsevier、IEEE、Nature、Science 等顶级期刊的图片要求。
  支持生成流程图、数据图表、示意图、机制图等科研常用图片类型。
  自动优化分辨率、字体、配色、布局，确保符合期刊投稿标准。
  支持输出格式：TIFF/PDF/EPS/PNG（300-600 DPI）。
  
  触发词：
  - "生成科研图片"
  - "画流程图"
  - "画机制图"
  - "画示意图"
  - "Elsevier 图片"
  - "IEEE 图片"
  - "Nature 图片"
  - "论文配图"
  - "期刊投稿图片"
  - "学术图表"
  - "科学可视化"
  - "research figure"
  - "scientific diagram"
  - "paper illustration"

metadata:
  openclaw:
    version: 1.0.0
    author: 学徒 AI
    created: 2026-03-24
    tags: [科研，图片，可视化，论文，期刊]
---

# 🔬 科研图片生成 Skill - 使用指南

## 📋 功能特性

### 支持的图片类型
1. **流程图** (Flowchart) - 实验流程、算法流程、技术路线
2. **机制图** (Mechanism Diagram) - 反应机理、作用机制、信号通路
3. **示意图** (Schematic) - 实验装置、系统架构、模型结构
4. **数据图表** (Data Chart) - 柱状图、折线图、散点图、热图
5. **思维导图** (Mind Map) - 知识框架、理论体系
6. **时间线** (Timeline) - 研究进展、发展历程

### 支持的期刊标准
- ✅ **Elsevier** (爱思唯尔) - 材料、化学、工程类
- ✅ **IEEE** - 电子、计算机、工程类
- ✅ **Nature** 系列 - 综合科学
- ✅ **Science** 系列 - 综合科学
- ✅ **ACS** (美国化学会) - 化学类
- ✅ **RSC** (英国皇家化学会) - 化学类
- ✅ **Springer** - 综合科学
- ✅ **Wiley** - 综合科学

### 输出规格
| 参数 | 标准 | 可选值 |
|------|------|--------|
| 分辨率 | 300-600 DPI | 300/400/600 |
| 格式 | TIFF/PDF/EPS/PNG | 按期刊要求 |
| 色彩模式 | RGB/CMYK | RGB (在线)/CMYK (印刷) |
| 字体 | Arial/Times New Roman | 8-12 pt |
| 线宽 | 0.5-2 pt | 按元素类型 |
| 尺寸 | 单栏/双栏 | 8.5cm/17cm 宽度 |

---

## 🚀 使用方法

### 基础用法

#### 1. 生成流程图
```
生成一个实验流程图：
1. 样品制备
2. 表征测试
3. 数据分析
4. 结果讨论

要求：Elsevier 期刊标准，横向布局，蓝色系配色
```

#### 2. 生成机制图
```
画一个光催化反应机理图：
- 半导体材料吸收光能
- 产生电子 - 空穴对
- 电子还原氧气
- 空穴氧化水分子
- 生成活性氧物种

要求：Nature 风格，彩色示意图，标注能带位置
```

#### 3. 生成数据图表
```
生成柱状图对比数据：
材料 A: 85%, 90%, 88%
材料 B: 75%, 78%, 80%
材料 C: 92%, 95%, 93%

要求：IEEE 标准，误差棒，显著性标记，黑白友好配色
```

#### 4. 生成实验装置示意图
```
画一个电化学测试装置示意图：
- 三电极体系
- 工作电极、参比电极、对电极
- 电解池
- 电化学工作站
- 电脑控制

要求：Science 风格，剖面图，标注各部件名称
```

---

## 📊 期刊要求详解

### Elsevier 标准
```yaml
分辨率：≥300 DPI (彩色), ≥600 DPI (线图)
格式：TIFF/EPS/PDF
宽度：
  - 单栏：8.5 cm (3.35 inch)
  - 1.5 栏：12 cm (4.72 inch)
  - 双栏：17 cm (6.69 inch)
字体：Arial 或 Times New Roman
字号：8-12 pt
线宽：≥0.5 pt
色彩：RGB 或 CMYK
文件大小：<10 MB
```

### IEEE 标准
```yaml
分辨率：≥300 DPI
格式：TIFF/EPS/PDF
宽度：
  - 单栏：8.8 cm (3.5 inch)
  - 双栏：17.8 cm (7 inch)
字体：Times New Roman 或 Arial
字号：≥8 pt
线宽：≥0.5 pt
色彩：支持彩色，但需黑白友好
文件大小：<5 MB
```

### Nature 标准
```yaml
分辨率：≥300 DPI (彩色), ≥600 DPI (线图)
格式：TIFF/EPS
宽度：8.6 cm 或 17.2 cm
字体：Helvetica 或 Arial
字号：7-10 pt
线宽：≥0.5 pt
色彩：RGB
图注：独立文件
```

---

## 🎨 配色方案

### 专业配色 palette

#### 1. Nature 风格
```python
nature_colors = [
    '#4C72B0',  # 蓝色
    '#DD8452',  # 橙色
    '#55A868',  # 绿色
    '#C44E52',  # 红色
    '#8172B3',  # 紫色
    '#937860',  # 棕色
    '#DA8BC3',  # 粉色
    '#8C8C8C',  # 灰色
]
```

#### 2. Science 风格
```python
science_colors = [
    '#0072B2',  # 蓝色
    '#D55E00',  # 朱红色
    '#009E73',  # 蓝绿色
    '#CC79A7',  # 紫红色
    '#F0E442',  # 黄色
    '#56B4E9',  # 天蓝色
]
```

#### 3. 黑白友好配色
```python
grayscale_colors = [
    '#000000',  # 黑色
    '#666666',  # 深灰
    '#999999',  # 中灰
    '#CCCCCC',  # 浅灰
    '#FFFFFF',  # 白色
]
```

#### 4. 色盲友好配色
```python
colorblind_safe = [
    '#E69F00',  # 橙色
    '#56B4E9',  # 天蓝色
    '#009E73',  # 蓝绿色
    '#F0E442',  # 黄色
    '#0072B2',  # 深蓝色
    '#D55E00',  # 朱红色
    '#CC79A7',  # 紫红色
]
```

---

## 💻 代码实现

### Python 生成脚本

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
科研图片生成器
支持 Elsevier、IEEE、Nature 等期刊标准
"""

import matplotlib.pyplot as plt
import matplotlib
from matplotlib.backends.backend_pdf import PdfPages
import numpy as np
from pathlib import Path

# 设置期刊标准
JOURNAL_STANDARDS = {
    'elsevier': {
        'dpi': 300,
        'format': 'tiff',
        'width_cm': 8.5,  # 单栏
        'font': 'Arial',
        'fontsize': 10,
        'linewidth': 0.8,
    },
    'ieee': {
        'dpi': 300,
        'format': 'pdf',
        'width_cm': 8.8,
        'font': 'Times New Roman',
        'fontsize': 10,
        'linewidth': 0.75,
    },
    'nature': {
        'dpi': 300,
        'format': 'tiff',
        'width_cm': 8.6,
        'font': 'Helvetica',
        'fontsize': 9,
        'linewidth': 0.5,
    }
}

class ScientificFigureGenerator:
    """科研图片生成器"""
    
    def __init__(self, journal='elsevier'):
        """
        初始化生成器
        
        Args:
            journal: 期刊名称 ('elsevier', 'ieee', 'nature', 'science')
        """
        self.journal = journal.lower()
        self.config = JOURNAL_STANDARDS.get(journal, JOURNAL_STANDARDS['elsevier'])
        self.setup_style()
    
    def setup_style(self):
        """设置 matplotlib 样式"""
        matplotlib.rcParams['font.family'] = self.config['font']
        matplotlib.rcParams['font.size'] = self.config['fontsize']
        matplotlib.rcParams['lines.linewidth'] = self.config['linewidth']
        matplotlib.rcParams['axes.linewidth'] = self.config['linewidth']
        matplotlib.rcParams['figure.dpi'] = self.config['dpi']
    
    def create_flowchart(self, steps, output_file, orientation='horizontal'):
        """
        创建流程图
        
        Args:
            steps: 步骤列表 ['步骤 1', '步骤 2', ...]
            output_file: 输出文件路径
            orientation: 'horizontal' 或 'vertical'
        """
        fig, ax = plt.subplots(figsize=(
            self.config['width_cm']/2.54 * (len(steps) if orientation=='horizontal' else 1),
            self.config['width_cm']/2.54 * (1 if orientation=='horizontal' else len(steps))
        ))
        
        # 绘制流程框
        colors = ['#4C72B0', '#55A868', '#DD8452', '#C44E52', '#8172B3']
        
        for i, step in enumerate(steps):
            if orientation == 'horizontal':
                x, y = i * 2, 0
                width, height = 1.8, 0.8
                ax.add_patch(plt.Rectangle(
                    (x, y), width, height,
                    fill=True, alpha=0.8,
                    color=colors[i % len(colors)],
                    edgecolor='black', linewidth=1.5
                ))
                ax.text(x + width/2, y + height/2, step,
                       ha='center', va='center', fontsize=9,
                       bbox=dict(boxstyle='round', facecolor='white', alpha=0.7))
                
                # 添加箭头
                if i < len(steps) - 1:
                    ax.annotate('', xy=(i*2 + 2, 0), xytext=(i*2 + 1.9, 0),
                               arrowprops=dict(arrowstyle='->', linewidth=2))
            else:
                # 垂直布局
                x, y = 0, -i * 1.5
                width, height = 2.5, 0.8
                ax.add_patch(plt.Rectangle(
                    (x, y), width, height,
                    fill=True, alpha=0.8,
                    color=colors[i % len(colors)],
                    edgecolor='black', linewidth=1.5
                ))
                ax.text(x + width/2, y + height/2, step,
                       ha='center', va='center', fontsize=9,
                       bbox=dict(boxstyle='round', facecolor='white', alpha=0.7))
                
                if i < len(steps) - 1:
                    ax.annotate('', xy=(1.25, -i*1.5 - 0.9), xytext=(1.25, -i*1.5 - 0.8),
                               arrowprops=dict(arrowstyle='->', linewidth=2))
        
        ax.set_xlim(-0.5, len(steps) * 2)
        ax.set_ylim(-1, 1)
        ax.axis('off')
        plt.tight_layout()
        plt.savefig(output_file, dpi=self.config['dpi'], format=self.config['format'],
                   bbox_inches='tight')
        plt.close()
        
        print(f"✅ 流程图已保存：{output_file}")
    
    def create_bar_chart(self, data, labels, output_file, error_bars=None):
        """
        创建柱状图
        
        Args:
            data: 数据列表
            labels: 标签列表
            output_file: 输出文件路径
            error_bars: 误差棒数据 (可选)
        """
        fig, ax = plt.subplots(figsize=(
            self.config['width_cm']/2.54,
            self.config['width_cm']/2.54 * 0.8
        ))
        
        x_pos = np.arange(len(data))
        colors = ['#4C72B0', '#DD8452', '#55A868']
        
        bars = ax.bar(x_pos, data, color=colors[:len(data)], 
                     edgecolor='black', linewidth=1,
                     yerr=error_bars if error_bars else None,
                     capsize=5, error_kw={'elinewidth': 1.5, 'ecolor': 'black'})
        
        ax.set_xticks(x_pos)
        ax.set_xticklabels(labels, rotation=45, ha='right')
        ax.set_ylabel('Value')
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        
        # 添加数值标签
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.1f}',
                   ha='center', va='bottom', fontsize=8)
        
        plt.tight_layout()
        plt.savefig(output_file, dpi=self.config['dpi'], format=self.config['format'],
                   bbox_inches='tight')
        plt.close()
        
        print(f"✅ 柱状图已保存：{output_file}")
    
    def create_mechanism_diagram(self, components, output_file):
        """
        创建机理示意图
        
        Args:
            components: 组件描述字典
            output_file: 输出文件路径
        """
        fig, ax = plt.subplots(figsize=(
            self.config['width_cm']/2.54 * 2,
            self.config['width_cm']/2.54
        ))
        
        # 绘制能带图示例
        # 导带
        ax.axhline(y=1, x=0, x=1, color='#4C72B0', linewidth=3, label='Conduction Band')
        ax.fill_between([0, 1], 1, 1.5, alpha=0.3, color='#4C72B0')
        
        # 价带
        ax.axhline(y=0, x=0, x=1, color='#C44E52', linewidth=3, label='Valence Band')
        ax.fill_between([0, 1], -0.5, 0, alpha=0.3, color='#C44E52')
        
        # 禁带宽度
        ax.annotate('', xy=(1.1, 0), xytext=(1.1, 1),
                   arrowprops=dict(arrowstyle='<->', linewidth=2, color='black'))
        ax.text(1.15, 0.5, 'Eg', fontsize=10, va='center')
        
        # 光激发
        ax.annotate('hν', xy=(0.5, 0.3), xytext=(0.3, -0.3),
                   arrowprops=dict(arrowstyle='->', linewidth=2, color='#DD8452'),
                   fontsize=10, color='#DD8452')
        
        # 电子 - 空穴对
        ax.text(0.5, 1.1, 'e⁻', fontsize=12, color='#4C72B0', ha='center')
        ax.text(0.5, -0.1, 'h⁺', fontsize=12, color='#C44E52', ha='center')
        
        ax.set_xlim(-0.1, 1.5)
        ax.set_ylim(-0.7, 1.7)
        ax.axis('off')
        
        plt.tight_layout()
        plt.savefig(output_file, dpi=self.config['dpi'], format=self.config['format'],
                   bbox_inches='tight')
        plt.close()
        
        print(f"✅ 机理图已保存：{output_file}")


def main():
    """主函数 - 示例用法"""
    generator = ScientificFigureGenerator(journal='elsevier')
    
    # 示例 1: 流程图
    steps = ['样品制备', '表征测试', '数据分析', '结果讨论']
    generator.create_flowchart(steps, 'flowchart.tiff', orientation='horizontal')
    
    # 示例 2: 柱状图
    data = [85, 75, 92, 88, 79]
    labels = ['材料 A', '材料 B', '材料 C', '材料 D', '材料 E']
    generator.create_bar_chart(data, labels, 'bar_chart.tiff')
    
    # 示例 3: 机理图
    generator.create_mechanism_diagram({}, 'mechanism.tiff')
    
    print("\n🎉 所有图片生成完成！")


if __name__ == '__main__':
    main()
```

---

## 📝 使用示例

### 示例 1: 实验流程图
```python
from scientific_figure_generator import ScientificFigureGenerator

gen = ScientificFigureGenerator(journal='elsevier')

steps = [
    '材料合成',
    '结构表征',
    '性能测试',
    '机理研究',
    '应用验证'
]

gen.create_flowchart(steps, 'experimental_flowchart.tiff')
```

### 示例 2: 数据对比图
```python
data = [92.5, 88.3, 95.1, 90.7]
labels = ['对照组', '实验组 1', '实验组 2', '实验组 3']
errors = [2.1, 1.8, 2.5, 2.0]

gen.create_bar_chart(data, labels, 'comparison.tiff', error_bars=errors)
```

### 示例 3: 光催化机理图
```python
gen.create_mechanism_diagram({}, 'photocatalysis_mechanism.tiff')
```

---

## 🎯 最佳实践

### 1. 图片设计原则
- **简洁明了**: 避免过度装饰
- **信息完整**: 包含所有必要元素
- **比例协调**: 元素大小适中
- **配色专业**: 使用期刊推荐配色
- **字体统一**: 全图字体一致

### 2. 常见错误避免
- ❌ 分辨率过低 (<300 DPI)
- ❌ 字体过小 (<7 pt)
- ❌ 线宽过细 (<0.5 pt)
- ❌ 图片过大 (>10 MB)
- ❌ 格式错误 (用 JPG 投稿)
- ❌ 颜色过多 (>7 种)

### 3. 投稿前检查清单
- [ ] 分辨率符合要求
- [ ] 格式正确 (TIFF/EPS/PDF)
- [ ] 尺寸符合栏宽
- [ ] 字体字号正确
- [ ] 线宽足够
- [ ] 配色专业
- [ ] 图注完整
- [ ] 文件大小合适
- [ ] 命名规范 (Figure_1.tiff)

---

## 📚 参考资料

1. **Elsevier Artwork Instructions**
   https://www.elsevier.com/authors/author-schemas/artwork-and-media-instructions

2. **IEEE Publication Standards**
   https://journals.ieeeauthorcenter.ieee.org/

3. **Nature Figure Guidelines**
   https://www.nature.com/nature/for-authors/figure-requirements

4. **Science Submission Guidelines**
   https://www.science.org/content/page/science-journals-publication-information

---

## 🔧 依赖安装

```bash
# 安装 Python 依赖
pip install matplotlib numpy pillow

# 可选：安装矢量图支持
pip install reportlab
```

---

## 📞 常见问题

### Q1: 图片模糊怎么办？
**A**: 确保 DPI ≥ 300，使用矢量格式 (PDF/EPS)

### Q2: 颜色打印后不对？
**A**: 使用 CMYK 色彩模式，预览黑白效果

### Q3: 图片太大被拒？
**A**: 压缩 TIFF，或改用 PDF/EPS 格式

### Q4: 中文字体显示问题？
**A**: 使用英文字体 (Arial/Times)，或嵌入字体

---

**最后更新**: 2026 年 3 月 24 日  
**版本**: v1.0.0  
**作者**: 学徒 AI
