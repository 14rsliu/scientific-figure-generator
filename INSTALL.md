# 📦 安装指南

**快速安装科学绘图库**

---

## ✅ 已安装的库

以下库已自动安装，可以直接使用：

```bash
✅ matplotlib 3.10.8
✅ numpy 2.4.3
✅ Pillow 12.1.1
✅ SciencePlots 2.2.1
```

---

## 🔧 安装步骤

### 方法 1: 自动安装（推荐）⭐

```bash
# 进入目录
cd /root/.openclaw/workspace/skills/scientific-figure-generator

# 一键安装所有依赖
pip install -r requirements.txt --break-system-packages
```

**优点**: 简单快速  
**缺点**: 使用系统 Python 环境

---

### 方法 2: 使用虚拟环境（最佳实践）

```bash
# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

**优点**: 隔离环境，不影响系统 Python  
**缺点**: 每次使用前需要激活

**激活虚拟环境**:
```bash
# Linux/Mac
source venv/bin/activate

# Windows
venv\Scripts\activate
```

---

### 方法 3: 使用 Conda（最稳定）

```bash
# 创建 conda 环境
conda create -n sci-fig python=3.10
conda activate sci-fig

# 安装依赖
conda install matplotlib numpy pillow
conda install -c conda-forge scienceplots proplot
```

**优点**: 依赖管理最好，最稳定  
**缺点**: 需要安装 Anaconda/Miniconda

---

## 📊 SciencePlots 样式

SciencePlots 已安装，可以使用以下精美样式：

### 可用样式列表

```python
import matplotlib.pyplot as plt
import scienceplots

# 单样式
plt.style.use('science')      # Science 风格
plt.style.use('nature')       # Nature 风格
plt.style.use('ieee')         # IEEE 风格
plt.style.use('no-latex')     # 不使用 LaTeX
plt.style.use('scatter')      # 散点图专用
plt.style.use('heatmap')      # 热图专用
plt.style.use('grid')         # 带网格
plt.style.use('bright')       # 明亮配色
plt.style.use('vibrant')      # 鲜艳配色
plt.style.use('muted')        # 柔和配色
plt.style.use('retro')        # 复古风格
plt.style.use('grayscale')    # 灰度风格

# 组合样式
plt.style.use(['science', 'grid'])
plt.style.use(['nature', 'bright'])
plt.style.use(['ieee', 'no-latex'])
```

### 示例代码

```python
import matplotlib.pyplot as plt
import scienceplots
import numpy as np

# 使用 Nature 风格
plt.style.use(['science', 'nature'])

x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

fig, ax = plt.subplots(figsize=(8, 6))
ax.plot(x, y1, label='sin(x)')
ax.plot(x, y2, label='cos(x)')
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.legend()
ax.set_title('Nature Style Example')

plt.savefig('nature_style.tiff', dpi=300)
plt.close()

print("✅ 已使用 SciencePlots Nature 风格生成图片")
```

---

## ⚠️ ProPlot 安装（可选）

ProPlot 是一个更强大的科学绘图库，但安装较复杂。

### 方法 A: 使用 Conda（推荐）

```bash
conda install -c conda-forge proplot
```

### 方法 B: 使用 Pip（可能失败）

```bash
# 需要先安装依赖
pip install numpy matplotlib

# 尝试安装 ProPlot
pip install proplot
```

**注意**: ProPlot 安装可能失败，因为它需要编译依赖。如果失败，使用 SciencePlots 就足够了！

---

## 🔍 验证安装

### 检查已安装的库

```bash
pip list | grep -i -E "matplotlib|numpy|pillow|scienceplots|proplot"
```

**预期输出**:
```
matplotlib             3.10.8
numpy                  2.4.3
Pillow                 12.1.1
SciencePlots           2.2.1
```

### 测试运行

```bash
# 测试 SciencePlots
python -c "import scienceplots; print('SciencePlots version:', scienceplots.__version__)"

# 测试生成图片
python figure_generator.py flowchart \
  -s "步骤 1，步骤 2，步骤 3" \
  -o test.tiff \
  -j elsevier
```

---

## 🐛 常见问题

### Q1: pip 安装失败，提示 externally-managed-environment

**解决**: 使用--break-system-packages 参数或虚拟环境

```bash
# 方法 1: 使用参数
pip install --break-system-packages -r requirements.txt

# 方法 2: 使用虚拟环境（推荐）
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

### Q2: ProPlot 安装失败

**解决**: ProPlot 是可选的，SciencePlots 已经足够好用！

如果一定要安装 ProPlot，使用 Conda：
```bash
conda install -c conda-forge proplot
```

---

### Q3: 中文字体显示问题

**解决**: SciencePlots 默认使用英文字体，如需中文：

```python
import matplotlib.pyplot as plt

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']  # 黑体
plt.rcParams['axes.unicode_minus'] = False

# 或使用英文字体（推荐）
plt.rcParams['font.family'] = 'Arial'
```

---

### Q4: 导入 SciencePlots 后样式没变化

**解决**: 确保在使用 plt.subplots() 之前应用样式

```python
import matplotlib.pyplot as plt
import scienceplots

# 先应用样式
plt.style.use(['science', 'nature'])

# 再创建图表
fig, ax = plt.subplots()
```

---

## 📚 参考资料

### SciencePlots
- **GitHub**: https://github.com/garrettj403/SciencePlots
- **文档**: https://scienceplots.readthedocs.io/
- **PyPI**: https://pypi.org/project/SciencePlots/

### ProPlot
- **GitHub**: https://github.com/proplot-dev/proplot
- **文档**: https://proplot.readthedocs.io/

### Matplotlib
- **官网**: https://matplotlib.org/
- **教程**: https://matplotlib.org/stable/tutorials/index.html

---

## ✅ 安装完成检查清单

- [ ] matplotlib 已安装 (≥3.5.0)
- [ ] numpy 已安装 (≥1.21.0)
- [ ] Pillow 已安装 (≥9.0.0)
- [ ] SciencePlots 已安装 (≥2.1.0)
- [ ] 测试运行成功
- [ ] 样式应用正常

---

**安装完成后，就可以开始生成精美的科研图片了！** 🎨🔬

**最后更新**: 2026 年 3 月 24 日
