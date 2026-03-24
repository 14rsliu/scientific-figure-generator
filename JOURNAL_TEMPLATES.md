# 📚 期刊模板大全

**支持 16 种顶级学术期刊模板**

---

## 🎯 支持的期刊列表

### 综合科学类 (6 种)

| 期刊 | 代码 | 影响因子 | 宽度 | 字体 | 分辨率 |
|------|------|----------|------|------|--------|
| **Nature** | `nature` | ~64 | 8.6 cm | Helvetica | 300 DPI |
| **Science** | `science` | ~63 | 8.6 cm | Helvetica | 300 DPI |
| **PNAS** | `pnas` | ~12 | 8.9 cm | Arial | 300 DPI |
| **Cell** | `cell` | ~66 | 8.6 cm | Helvetica | 300 DPI |
| **Elsevier** | `elsevier` |  varies | 8.5 cm | Arial | 300 DPI |
| **IEEE** | `ieee` | varies | 8.8 cm | Times | 300 DPI |

---

### 化学类 (3 种)

| 期刊 | 代码 | 影响因子 | 宽度 | 字体 | 线宽 |
|------|------|----------|------|------|------|
| **ACS** | `acs` | ~16 | 8.5 cm | Arial | 1.0 pt |
| **RSC** | `rsc` | ~8 | 8.5 cm | Arial | 0.75 pt |
| **Wiley** | `wiley` | varies | 8.5 cm | Times | 0.75 pt |

---

### 工程类 (3 种)

| 期刊 | 代码 | 领域 | 宽度 | 字体 | 格式 |
|------|------|------|------|------|------|
| **ASME** | `asme` | 机械工程 | 8.8 cm | Times | TIFF |
| **AIAA** | `aiaa` | 航空航天 | 8.8 cm | Times | TIFF |
| **IEEE** | `ieee` | 电子/计算机 | 8.8 cm | Times | PDF |

---

### 医学类 (2 种)

| 期刊 | 代码 | 影响因子 | 宽度 | 字体 | 特点 |
|------|------|----------|------|------|------|
| **Lancet** | `lancet` | ~168 | 8.6 cm | Arial | 高清晰度 |
| **NEJM** | `nejm` | ~158 | 8.9 cm | Georgia | 专业医学 |

---

### 物理类 (2 种)

| 期刊 | 代码 | 领域 | 宽度 | 字体 | 格式 |
|------|------|------|------|------|------|
| **APS** | `aps` | 物理 | 8.8 cm | Times | PDF |
| **AIP** | `aip` | 应用物理 | 8.8 cm | Times | PDF |

---

## 🎨 使用示例

### 1. Nature 系列
```bash
python figure_generator.py flowchart \
  -s "实验设计，样品制备，测试分析，结果讨论" \
  -o nature_flowchart.tiff \
  -j nature \
  -p nature
```

### 2. Science 系列
```bash
python figure_generator.py bar \
  -d "85,78,92,88,75" \
  -l "A,B,C,D,E" \
  -o science_bar.tiff \
  -j science \
  -p science
```

### 3. Cell (生命科学)
```bash
python figure_generator.py mechanism \
  -o cell_mechanism.tiff \
  -j cell \
  -t "Cell Signaling Pathway"
```

### 4. PNAS (美国科学院院刊)
```bash
python figure_generator.py line \
  -d "0,10,20,30,40,50" \
  -l "0h,1h,2h,3h,4h,5h" \
  -o pnas_kinetics.tiff \
  -j pnas \
  -t "Kinetic Analysis"
```

### 5. ACS (美国化学会)
```bash
python figure_generator.py flowchart \
  -s "合成，表征，测试，应用" \
  -o acs_synthesis.tiff \
  -j acs \
  -p material
```

### 6. RSC (英国皇家化学会)
```bash
python figure_generator.py bar \
  -d "92.5,88.3,95.1" \
  -l "Cat A,Cat B,Cat C" \
  -o rsc_catalysis.tiff \
  -j rsc \
  -t "Catalytic Performance"
```

### 7. The Lancet (柳叶刀)
```bash
python figure_generator.py bar \
  -d "75,82,68,91" \
  -l "对照组，治疗组 1，治疗组 2，治疗组 3" \
  -o lancet_clinical.tiff \
  -j lancet \
  -t "Clinical Trial Results"
```

### 8. NEJM (新英格兰医学杂志)
```bash
python figure_generator.py line \
  -d "0,7,14,21,28,35" \
  -l "第 0 天，第 7 天，第 14 天，第 21 天，第 28 天，第 35 天" \
  -o nejm_survival.tiff \
  -j nejm \
  -t "Survival Curve"
```

### 9. APS (美国物理学会)
```bash
python figure_generator.py line \
  -d "0,1,2,3,4,5" \
  -l "0K,100K,200K,300K,400K,500K" \
  -o aps_physics.tiff \
  -j aps \
  -t "Temperature Dependence"
```

### 10. ASME (美国机械工程师学会)
```bash
python figure_generator.py flowchart \
  -s "设计，仿真，制造，测试，优化" \
  -o asme_process.tiff \
  -j asme \
  -t "Engineering Design Process"
```

---

## 📊 期刊要求详解

### Nature 系列
```yaml
分辨率：≥300 DPI (彩色), ≥600 DPI (线图)
格式：TIFF/EPS
宽度：
  - 单栏：8.6 cm (3.39 inch)
  - 双栏：17.2 cm (6.77 inch)
字体：Helvetica 或 Arial
字号：7-10 pt
线宽：≥0.5 pt
色彩：RGB
图注：独立文件提交
```

### Science 系列
```yaml
分辨率：≥300 DPI
格式：TIFF/EPS
宽度：
  - 单栏：8.6 cm
  - 双栏：17.2 cm
字体：Helvetica 或 Arial
字号：8-10 pt
线宽：≥0.5 pt
色彩：RGB 或 CMYK
```

### Cell 系列
```yaml
分辨率：≥300 DPI
格式：TIFF/EPS/PDF
宽度：
  - 单栏：8.6 cm
  - 双栏：17.2 cm
字体：Helvetica 或 Arial
字号：8-10 pt
线宽：≥0.5 pt
色彩：RGB
```

### PNAS
```yaml
分辨率：≥300 DPI
格式：TIFF/EPS
宽度：
  - 单栏：8.9 cm (3.5 inch)
  - 双栏：17.8 cm (7 inch)
字体：Arial 或 Times New Roman
字号：8-10 pt
线宽：≥0.75 pt
色彩：RGB 或 CMYK
```

### ACS (美国化学会)
```yaml
分辨率：≥300 DPI
格式：TIFF/EPS/PDF
宽度：
  - 单栏：8.5 cm (3.35 inch)
  - 双栏：17 cm (6.7 inch)
字体：Arial 或 Times New Roman
字号：8-12 pt
线宽：≥1.0 pt (较粗)
色彩：RGB 或 CMYK
```

### RSC (英国皇家化学会)
```yaml
分辨率：≥300 DPI
格式：TIFF/EPS
宽度：
  - 单栏：8.5 cm
  - 双栏：17 cm
字体：Arial 或 Times New Roman
字号：9-11 pt
线宽：≥0.75 pt
色彩：RGB
```

### IEEE
```yaml
分辨率：≥300 DPI
格式：PDF/EPS/TIFF
宽度：
  - 单栏：8.8 cm (3.5 inch)
  - 双栏：17.8 cm (7 inch)
字体：Times New Roman 或 Arial
字号：≥8 pt
线宽：≥0.75 pt
色彩：支持彩色，需黑白友好
```

### The Lancet (柳叶刀)
```yaml
分辨率：≥300 DPI
格式：TIFF/EPS
宽度：
  - 单栏：8.6 cm
  - 双栏：17.2 cm
字体：Arial 或 Helvetica
字号：8-10 pt
线宽：≥0.5 pt
色彩：RGB 或 CMYK
```

### NEJM (新英格兰医学杂志)
```yaml
分辨率：≥300 DPI
格式：TIFF/EPS
宽度：
  - 单栏：8.9 cm
  - 双栏：17.8 cm
字体：Georgia 或 Times New Roman
字号：8-10 pt
线宽：≥0.5 pt
色彩：RGB 或 CMYK
```

---

## 🎯 快速选择指南

### 按学科选择

#### 材料科学/化学
- **首选**: ACS, RSC
- **综合**: Elsevier, Nature, Science
- **工程**: IEEE, ASME

#### 生命科学/医学
- **顶级**: Cell, Nature, Science
- **医学**: Lancet, NEJM
- **综合**: PNAS, Elsevier

#### 物理/工程
- **物理**: APS, AIP
- **工程**: IEEE, ASME, AIAA
- **综合**: Elsevier, Nature, Science

#### 计算机/电子
- **首选**: IEEE
- **综合**: Elsevier, Nature, Science

---

## 💡 使用技巧

### 1. 查看期刊要求
```bash
# 使用 Python 查看
python -c "
from figure_generator import JOURNAL_STANDARDS
import json

for journal, config in JOURNAL_STANDARDS.items():
    print(f'{journal}: {config[\"description\"]}')
"
```

### 2. 批量生成不同期刊版本
```bash
for journal in nature science cell pnas; do
  python figure_generator.py flowchart \
    -s "步骤 1，步骤 2，步骤 3" \
    -o flowchart_${journal}.tiff \
    -j ${journal}
done
```

### 3. 使用 Python API
```python
from figure_generator import ScientificFigureGenerator

# 生成 Nature 风格
gen_nature = ScientificFigureGenerator(journal='nature')
gen_nature.create_flowchart(steps, 'nature_figure.tiff')

# 生成 ACS 风格
gen_acs = ScientificFigureGenerator(journal='acs')
gen_acs.create_bar_chart(data, labels, 'acs_figure.tiff')

# 生成 Cell 风格
gen_cell = ScientificFigureGenerator(journal='cell')
gen_cell.create_mechanism_diagram('cell_figure.tiff')
```

---

## 📈 影响因子参考

### 顶级期刊 (IF > 50)
- **Nature**: ~64
- **Science**: ~63
- **Cell**: ~66
- **The Lancet**: ~168
- **NEJM**: ~158

### 优秀期刊 (IF 10-50)
- **PNAS**: ~12
- **ACS 系列**: 8-30 (因期刊而异)
- **Nature Communications**: ~17
- **Science Advances**: ~14

### 专业期刊 (IF 5-10)
- **RSC 系列**: 5-10
- **Elsevier 系列**: varies
- **IEEE 系列**: varies

---

## ⚠️ 注意事项

### 1. 投稿前检查
- [ ] 确认期刊具体要求
- [ ] 检查分辨率
- [ ] 确认尺寸
- [ ] 检查字体
- [ ] 确认文件格式
- [ ] 检查色彩模式

### 2. 常见错误
- ❌ 分辨率不足
- ❌ 尺寸不符合栏宽
- ❌ 字体错误
- ❌ 线宽过细
- ❌ 文件格式错误

### 3. 最佳实践
- ✅ 使用模板自动生成
- ✅ 投稿前仔细检查
- ✅ 保留原始文件
- ✅ 准备多种格式

---

## 📚 官方链接

- **Nature**: https://www.nature.com/nature/for-authors/figure-requirements
- **Science**: https://www.science.org/content/page/science-journals-publication-information
- **Cell**: https://www.cell.com/cell/authors
- **PNAS**: https://www.pnas.org/author-center
- **ACS**: https://pubs.acs.org/page/submission/artwork.html
- **RSC**: https://www.rsc.org/journals-books-databases/instructions-authors/
- **IEEE**: https://journals.ieeeauthorcenter.ieee.org/
- **The Lancet**: https://www.thelancet.com/authors
- **NEJM**: https://www.nejm.org/author-center

---

**最后更新**: 2026 年 3 月 24 日  
**支持期刊数**: 16 种  
**版本**: v1.1.0
