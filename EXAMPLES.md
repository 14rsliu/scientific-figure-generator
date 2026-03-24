# 📖 使用示例 - 科研图片生成器

本文档提供详细的科研图片生成示例，涵盖常见科研场景。

---

## 📊 示例 1: 材料合成流程图

### 场景
描述纳米材料的合成步骤

### 代码
```python
from figure_generator import ScientificFigureGenerator

gen = ScientificFigureGenerator(journal='acs', palette='material')

steps = [
    '前驱体溶液制备',
    '水热反应 (180°C, 12h)',
    '离心洗涤 (3 次)',
    '真空干燥 (60°C)',
    '高温煅烧 (500°C)',
    '表征测试'
]

gen.create_flowchart(
    steps, 
    'synthesis_flowchart.tiff',
    orientation='horizontal',
    title='材料合成流程图'
)
```

### 输出
- 文件：`synthesis_flowchart.tiff`
- 格式：TIFF (LZW 压缩)
- 分辨率：300 DPI
- 尺寸：17 × 10 cm (双栏)

---

## 📈 示例 2: 性能对比柱状图

### 场景
对比不同材料的催化性能

### 代码
```python
from figure_generator import ScientificFigureGenerator

gen = ScientificFigureGenerator(journal='ieee', palette='colorblind')

# 实验数据
data = [92.5, 88.3, 95.1, 90.7, 87.2]
labels = ['Sample A', 'Sample B', 'Sample C', 'Sample D', 'Sample E']
errors = [2.1, 1.8, 2.5, 2.0, 1.9]  # 标准差

gen.create_bar_chart(
    data, 
    labels, 
    'performance_comparison.tiff',
    error_bars=errors,
    title='Photocatalytic Performance',
    ylabel='Degradation Efficiency (%)'
)
```

### 输出
- 文件：`performance_comparison.tiff`
- 格式：TIFF
- 分辨率：300 DPI
- 特点：色盲友好配色，带误差棒

---

## ⚗️ 示例 3: 光催化机理图

### 场景
展示半导体光催化反应机理

### 代码
```python
from figure_generator import ScientificFigureGenerator

gen = ScientificFigureGenerator(journal='nature', palette='science')

gen.create_mechanism_diagram(
    'photocatalysis_mechanism.tiff',
    title='Photocatalytic Mechanism'
)
```

### 输出
- 文件：`photocatalysis_mechanism.tiff`
- 格式：TIFF
- 分辨率：300 DPI
- 特点：Nature 风格，包含能带结构和反应路径

---

## 📉 示例 4: 时间序列折线图

### 场景
展示反应过程中的浓度变化

### 代码
```python
from figure_generator import ScientificFigureGenerator
import numpy as np

gen = ScientificFigureGenerator(journal='elsevier', palette='nature')

# 时间数据 (分钟)
time = np.array([0, 15, 30, 45, 60, 90, 120])

# 不同样品的浓度变化
concentration_1 = [100, 85, 72, 58, 45, 28, 15]
concentration_2 = [100, 90, 82, 75, 68, 55, 42]
concentration_3 = [100, 78, 60, 45, 32, 18, 8]

gen.create_line_chart(
    time,
    [concentration_1, concentration_2, concentration_3],
    ['Catalyst A', 'Catalyst B', 'Catalyst C'],
    'kinetic_curves.tiff',
    title='Kinetic Curves',
    xlabel='Time (min)',
    ylabel='Concentration (%)'
)
```

### 输出
- 文件：`kinetic_curves.tiff`
- 格式：TIFF
- 分辨率：300 DPI
- 特点：多条曲线对比，带图例

---

## 🔬 示例 5: 实验装置示意图

### 场景
描述电化学测试装置

### 代码
```python
import matplotlib.pyplot as plt
import matplotlib.patches as patches

fig, ax = plt.subplots(figsize=(17/2.54, 10/2.54))

# 电解池
ax.add_patch(patches.Rectangle((2, 1), 6, 8, fill=False, linewidth=2))

# 工作电极
ax.add_patch(patches.Rectangle((3, 3), 1, 4, color='#4C72B0', linewidth=1.5))
ax.text(3.5, 7.5, 'Working Electrode', ha='center', fontsize=9)

# 参比电极
ax.add_patch(patches.Rectangle((5, 4), 0.8, 3, color='#DD8452', linewidth=1.5))
ax.text(5.4, 7.5, 'Reference Electrode', ha='center', fontsize=9)

# 对电极
ax.add_patch(patches.Rectangle((7, 3), 1, 4, color='#55A868', linewidth=1.5))
ax.text(7.5, 7.5, 'Counter Electrode', ha='center', fontsize=9)

# 电解液
ax.fill_between([2.2, 7.8], 1, 6, alpha=0.3, color='#CCCCCC')
ax.text(5, 6.5, 'Electrolyte', ha='center', fontsize=9)

# 电化学工作站
ax.add_patch(patches.Rectangle((10, 2), 4, 6, fill=False, linewidth=2, 
                              linestyle='--', label='Potentiostat'))
ax.text(12, 5, 'Electrochemical\nWorkstation', ha='center', fontsize=9)

# 连接线
ax.plot([4, 10], [5, 5], 'k-', linewidth=1)
ax.plot([5.4, 10], [5.5, 5.5], 'k-', linewidth=1)
ax.plot([7, 10], [5, 5], 'k-', linewidth=1)

ax.set_xlim(0, 16)
ax.set_ylim(0, 10)
ax.axis('off')
ax.set_title('Electrochemical Cell Setup', fontsize=12, fontweight='bold', pad=20)

plt.tight_layout()
plt.savefig('electrochemical_cell.tiff', dpi=300, bbox_inches='tight', 
           compression='tiff_lzw')
plt.close()

print("✅ 实验装置图已保存：electrochemical_cell.tiff")
```

### 输出
- 文件：`electrochemical_cell.tiff`
- 格式：TIFF
- 分辨率：300 DPI
- 尺寸：17 × 10 cm (双栏)

---

## 📊 示例 6: 多子图组合

### 场景
组合多个图表展示完整研究

### 代码
```python
import matplotlib.pyplot as plt
import numpy as np

fig, axes = plt.subplots(2, 2, figsize=(17/2.54, 17/2.54))

# 子图 1: XRD 图谱
xrd_x = np.linspace(10, 80, 200)
xrd_y = np.exp(-(xrd_x - 25)**2 / 10) + 0.5*np.exp(-(xrd_x - 35)**2 / 8)
axes[0, 0].plot(xrd_x, xrd_y, linewidth=2, color='#4C72B0')
axes[0, 0].set_xlabel('2θ (degree)', fontsize=10)
axes[0, 0].set_ylabel('Intensity (a.u.)', fontsize=10)
axes[0, 0].set_title('XRD Pattern', fontsize=11, fontweight='bold')
axes[0, 0].grid(True, alpha=0.3)

# 子图 2: SEM 图像模拟
sem_data = np.random.rand(50, 50)
im = axes[0, 1].imshow(sem_data, cmap='gray')
axes[0, 1].set_title('SEM Image', fontsize=11, fontweight='bold')
axes[0, 1].axis('off')

# 子图 3: 柱状图
categories = ['A', 'B', 'C', 'D']
values = [75, 82, 68, 91]
axes[1, 0].bar(categories, values, color=['#4C72B0', '#DD8452', '#55A868', '#C44E52'])
axes[1, 0].set_ylabel('Value', fontsize=10)
axes[1, 0].set_title('Performance', fontsize=11, fontweight='bold')

# 子图 4: 机理图
axes[1, 1].axis('off')
axes[1, 1].text(0.5, 0.5, 'Mechanism\nDiagram', ha='center', va='center',
               fontsize=14, fontweight='bold',
               bbox=dict(boxstyle='round', facecolor='#CCCCCC', alpha=0.5))

plt.tight_layout()
plt.savefig('composite_figure.tiff', dpi=300, bbox_inches='tight',
           compression='tiff_lzw')
plt.close()

print("✅ 组合图已保存：composite_figure.tiff")
```

### 输出
- 文件：`composite_figure.tiff`
- 格式：TIFF
- 分辨率：300 DPI
- 尺寸：17 × 17 cm (双栏正方形)
- 特点：4 个子图组合 (2×2 布局)

---

## 🎨 示例 7: 不同期刊风格对比

### 场景
同一数据用不同期刊风格展示

### 代码
```python
from figure_generator import ScientificFigureGenerator

data = [85, 78, 92, 88, 75]
labels = ['A', 'B', 'C', 'D', 'E']

journals = ['elsevier', 'ieee', 'nature', 'acs']

for journal in journals:
    gen = ScientificFigureGenerator(journal=journal, palette='nature')
    gen.create_bar_chart(
        data, labels, 
        f'comparison_{journal}.tiff',
        title=f'{journal.upper()} Style'
    )

print("✅ 已生成 4 种期刊风格的对比图")
```

### 输出
- `comparison_elsevier.tiff` - Elsevier 风格
- `comparison_ieee.tiff` - IEEE 风格
- `comparison_nature.tiff` - Nature 风格
- `comparison_acs.tiff` - ACS 风格

---

## 💡 使用技巧

### 1. 批量生成
```python
import os

os.makedirs('outputs', exist_ok=True)

for i, journal in enumerate(['elsevier', 'ieee', 'nature']):
    gen = ScientificFigureGenerator(journal=journal)
    gen.create_flowchart(steps, f'outputs/flowchart_{journal}.tiff')
```

### 2. 自定义配色
```python
custom_colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8']
gen = ScientificFigureGenerator(journal='elsevier')
gen.colors = custom_colors  # 覆盖默认配色
```

### 3. 调整尺寸
```python
# 双栏宽度
gen.config['width_cm'] = 17

# 正方形
gen.config['width_cm'] = 10
gen.config['height_cm'] = 10
```

---

## 📝 投稿前检查

使用以下 checklist 确保图片符合要求:

```markdown
## 图片质量检查清单

### 基本要求
- [ ] 分辨率 ≥300 DPI (彩色) 或 600 DPI (线图)
- [ ] 格式正确 (TIFF/EPS/PDF)
- [ ] 文件大小 <10 MB (Elsevier) 或 <5 MB (IEEE)

### 尺寸要求
- [ ] 单栏图宽度：8.5-8.8 cm
- [ ] 双栏图宽度：17-17.8 cm
- [ ] 高度不超过 24 cm

### 字体要求
- [ ] 使用 Arial/Times New Roman/Helvetica
- [ ] 字号 ≥8 pt
- [ ] 全图字体统一

### 线条要求
- [ ] 线宽 ≥0.5 pt
- [ ] 边框清晰
- [ ] 箭头明显

### 配色要求
- [ ] 配色专业
- [ ] 黑白打印可区分
- [ ] 色盲友好 (可选)

### 内容要求
- [ ] 图注完整
- [ ] 比例尺/标尺
- [ ] 误差棒 (如有需要)
- [ ] 显著性标记
- [ ] 图例清晰
```

---

**最后更新**: 2026 年 3 月 24 日  
**版本**: v1.0.0
