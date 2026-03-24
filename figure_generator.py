#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
科研图片生成器 - Scientific Figure Generator
符合 Elsevier、IEEE、Nature 等期刊标准
"""

import matplotlib.pyplot as plt
import matplotlib
from matplotlib.backends.backend_pdf import PdfPages
import numpy as np
from pathlib import Path
import argparse
import sys

# 尝试导入 SciencePlots（如果已安装）
try:
    import scienceplots
    HAS_SCIENCEPLOTS = True
    print("✅ SciencePlots 已加载，可使用 Nature/Science 风格")
except ImportError:
    HAS_SCIENCEPLOTS = False
    print("⚠️  SciencePlots 未安装，使用默认样式")

# 期刊标准配置
JOURNAL_STANDARDS = {
    # 综合科学类
    'elsevier': {
        'dpi': 300,
        'format': 'tiff',
        'width_cm': 8.5,
        'height_cm': 10,
        'font': 'Arial',
        'fontsize': 10,
        'linewidth': 0.8,
        'compression': 'tiff_lzw',
        'description': 'Elsevier (爱思唯尔) - 材料、化学、工程类',
    },
    'ieee': {
        'dpi': 300,
        'format': 'pdf',
        'width_cm': 8.8,
        'height_cm': 10,
        'font': 'Times New Roman',
        'fontsize': 10,
        'linewidth': 0.75,
        'description': 'IEEE - 电子、计算机、工程类',
    },
    'nature': {
        'dpi': 300,
        'format': 'tiff',
        'width_cm': 8.6,
        'height_cm': 10,
        'font': 'Helvetica',
        'fontsize': 9,
        'linewidth': 0.5,
        'compression': 'tiff_lzw',
        'description': 'Nature 系列 - 综合科学',
    },
    'science': {
        'dpi': 300,
        'format': 'tiff',
        'width_cm': 8.6,
        'height_cm': 10,
        'font': 'Helvetica',
        'fontsize': 9,
        'linewidth': 0.5,
        'compression': 'tiff_lzw',
        'description': 'Science 系列 - 综合科学',
    },
    'pnas': {
        'dpi': 300,
        'format': 'tiff',
        'width_cm': 8.9,
        'height_cm': 10,
        'font': 'Arial',
        'fontsize': 9,
        'linewidth': 0.75,
        'compression': 'tiff_lzw',
        'description': 'PNAS (美国科学院院刊) - 综合科学',
    },
    'cell': {
        'dpi': 300,
        'format': 'tiff',
        'width_cm': 8.6,
        'height_cm': 10,
        'font': 'Helvetica',
        'fontsize': 9,
        'linewidth': 0.5,
        'compression': 'tiff_lzw',
        'description': 'Cell 系列 - 生命科学',
    },
    
    # 化学类
    'acs': {
        'dpi': 300,
        'format': 'tiff',
        'width_cm': 8.5,
        'height_cm': 10,
        'font': 'Arial',
        'fontsize': 10,
        'linewidth': 1.0,
        'compression': 'tiff_lzw',
        'description': 'ACS (美国化学会) - 化学类',
    },
    'rsc': {
        'dpi': 300,
        'format': 'tiff',
        'width_cm': 8.5,
        'height_cm': 10,
        'font': 'Arial',
        'fontsize': 9,
        'linewidth': 0.75,
        'compression': 'tiff_lzw',
        'description': 'RSC (英国皇家化学会) - 化学类',
    },
    'wiley': {
        'dpi': 300,
        'format': 'tiff',
        'width_cm': 8.5,
        'height_cm': 10,
        'font': 'Times New Roman',
        'fontsize': 9,
        'linewidth': 0.75,
        'compression': 'tiff_lzw',
        'description': 'Wiley - 综合科学',
    },
    'springer': {
        'dpi': 300,
        'format': 'tiff',
        'width_cm': 8.5,
        'height_cm': 10,
        'font': 'Arial',
        'fontsize': 9,
        'linewidth': 0.75,
        'compression': 'tiff_lzw',
        'description': 'Springer - 综合科学',
    },
    
    # 工程类
    'asme': {
        'dpi': 300,
        'format': 'tiff',
        'width_cm': 8.8,
        'height_cm': 10,
        'font': 'Times New Roman',
        'fontsize': 10,
        'linewidth': 0.75,
        'description': 'ASME (美国机械工程师学会) - 机械工程',
    },
    'aiaa': {
        'dpi': 300,
        'format': 'tiff',
        'width_cm': 8.8,
        'height_cm': 10,
        'font': 'Times New Roman',
        'fontsize': 10,
        'linewidth': 0.75,
        'description': 'AIAA (美国航空航天学会) - 航空航天',
    },
    
    # 医学类
    'lancet': {
        'dpi': 300,
        'format': 'tiff',
        'width_cm': 8.6,
        'height_cm': 10,
        'font': 'Arial',
        'fontsize': 9,
        'linewidth': 0.5,
        'compression': 'tiff_lzw',
        'description': 'Lancet (柳叶刀) - 医学',
    },
    'nejm': {
        'dpi': 300,
        'format': 'tiff',
        'width_cm': 8.9,
        'height_cm': 10,
        'font': 'Georgia',
        'fontsize': 9,
        'linewidth': 0.5,
        'compression': 'tiff_lzw',
        'description': 'NEJM (新英格兰医学杂志) - 医学',
    },
    
    # 物理类
    'aps': {
        'dpi': 300,
        'format': 'pdf',
        'width_cm': 8.8,
        'height_cm': 10,
        'font': 'Times New Roman',
        'fontsize': 10,
        'linewidth': 0.75,
        'description': 'APS (美国物理学会) - 物理',
    },
    'aip': {
        'dpi': 300,
        'format': 'pdf',
        'width_cm': 8.8,
        'height_cm': 10,
        'font': 'Times New Roman',
        'fontsize': 10,
        'linewidth': 0.75,
        'description': 'AIP (美国物理联合会) - 物理',
    },
}

# 专业配色方案
COLOR_PALETTES = {
    'nature': ['#4C72B0', '#DD8452', '#55A868', '#C44E52', '#8172B3', '#937860', '#DA8BC3', '#8C8C8C'],
    'science': ['#0072B2', '#D55E00', '#009E73', '#CC79A7', '#F0E442', '#56B4E9'],
    'ieee': ['#0072B2', '#D55E00', '#009E73', '#CC79A7', '#F0E442', '#56B4E9'],
    'grayscale': ['#000000', '#666666', '#999999', '#CCCCCC', '#FFFFFF'],
    'colorblind': ['#E69F00', '#56B4E9', '#009E73', '#F0E442', '#0072B2', '#D55E00', '#CC79A7'],
    'material': ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', '#8c564b', '#e377c2', '#7f7f7f'],
}


class ScientificFigureGenerator:
    """科研图片生成器"""
    
    def __init__(self, journal='elsevier', palette='nature'):
        """
        初始化生成器
        
        Args:
            journal: 期刊名称 ('elsevier', 'ieee', 'nature', 'science', 'acs', 'rsc')
            palette: 配色方案 ('nature', 'science', 'ieee', 'grayscale', 'colorblind', 'material')
        """
        self.journal = journal.lower()
        self.palette = palette.lower()
        self.config = JOURNAL_STANDARDS.get(journal, JOURNAL_STANDARDS['elsevier'])
        self.colors = COLOR_PALETTES.get(palette, COLOR_PALETTES['nature'])
        self.setup_style()
    
    def setup_style(self):
        """设置 matplotlib 样式"""
        # SciencePlots 支持的期刊样式
        scienceplots_journals = ['nature', 'science', 'ieee']
        
        # 如果使用 SciencePlots 且期刊支持
        if HAS_SCIENCEPLOTS and self.journal in scienceplots_journals:
            plt.style.use(['science', self.journal, 'no-latex'])
        elif HAS_SCIENCEPLOTS:
            # 使用通用 science 风格
            plt.style.use(['science', 'no-latex'])
        
        # 设置字体和尺寸（总是应用）
        matplotlib.rcParams['font.family'] = self.config['font']
        matplotlib.rcParams['font.size'] = self.config['fontsize']
        matplotlib.rcParams['lines.linewidth'] = self.config['linewidth']
        matplotlib.rcParams['axes.linewidth'] = self.config['linewidth']
        matplotlib.rcParams['figure.dpi'] = self.config['dpi']
        matplotlib.rcParams['axes.spines.top'] = False
        matplotlib.rcParams['axes.spines.right'] = False
    
    def create_flowchart(self, steps, output_file, orientation='horizontal', title=None):
        """
        创建流程图
        
        Args:
            steps: 步骤列表 ['步骤 1', '步骤 2', ...]
            output_file: 输出文件路径
            orientation: 'horizontal' 或 'vertical'
            title: 图表标题 (可选)
        """
        n_steps = len(steps)
        
        if orientation == 'horizontal':
            fig_width = self.config['width_cm'] / 2.54 * max(n_steps * 1.2, 3)
            fig_height = self.config['height_cm'] / 2.54 * 0.8
        else:
            fig_width = self.config['width_cm'] / 2.54 * 0.8
            fig_height = self.config['height_cm'] / 2.54 * max(n_steps * 1.5, 3)
        
        fig, ax = plt.subplots(figsize=(fig_width, fig_height))
        
        for i, step in enumerate(steps):
            if orientation == 'horizontal':
                x, y = i * 2, 0
                width, height = 1.8, 0.8
                
                # 使用 FancyBboxPatch 代替 Rectangle 以支持圆角
                from matplotlib.patches import FancyBboxPatch
                ax.add_patch(FancyBboxPatch(
                    (x, y), width, height,
                    boxstyle='round,pad=0.3',
                    fill=True, alpha=0.8,
                    facecolor=self.colors[i % len(self.colors)],
                    edgecolor='black', linewidth=1.5
                ))
                
                ax.text(x + width/2, y + height/2, step,
                       ha='center', va='center', fontsize=self.config['fontsize']-1,
                       bbox=dict(boxstyle='round', facecolor='white', alpha=0.7))
                
                if i < n_steps - 1:
                    ax.annotate('', xy=(i*2 + 2, 0), xytext=(i*2 + 1.9, 0),
                               arrowprops=dict(arrowstyle='->', linewidth=2, color='black'))
            else:
                x, y = 0, -i * 1.5
                width, height = 2.5, 0.8
                
                ax.add_patch(plt.Rectangle(
                    (x, y), width, height,
                    fill=True, alpha=0.8,
                    color=self.colors[i % len(self.colors)],
                    edgecolor='black', linewidth=1.5
                ))
                
                ax.text(x + width/2, y + height/2, step,
                       ha='center', va='center', fontsize=self.config['fontsize']-1,
                       bbox=dict(boxstyle='round', facecolor='white', alpha=0.7))
                
                if i < n_steps - 1:
                    ax.annotate('', xy=(1.25, -i*1.5 - 0.9), xytext=(1.25, -i*1.5 - 0.8),
                               arrowprops=dict(arrowstyle='->', linewidth=2, color='black'))
        
        if orientation == 'horizontal':
            ax.set_xlim(-0.5, n_steps * 2)
            ax.set_ylim(-1, 1)
        else:
            ax.set_xlim(-0.5, 3)
            ax.set_ylim(-n_steps * 1.5, 0.5)
        
        ax.axis('off')
        
        if title:
            ax.set_title(title, fontsize=self.config['fontsize']+2, fontweight='bold', pad=20)
        
        plt.tight_layout()
        
        # 保存文件
        self._save_figure(fig, output_file)
        plt.close()
        
        print(f"✅ 流程图已保存：{output_file}")
        return output_file
    
    def create_bar_chart(self, data, labels, output_file, error_bars=None, title=None, ylabel='Value'):
        """
        创建柱状图
        
        Args:
            data: 数据列表
            labels: 标签列表
            output_file: 输出文件路径
            error_bars: 误差棒数据 (可选)
            title: 图表标题
            ylabel: Y 轴标签
        """
        fig_width = self.config['width_cm'] / 2.54
        fig_height = self.config['height_cm'] / 2.54 * 0.8
        
        fig, ax = plt.subplots(figsize=(fig_width, fig_height))
        
        x_pos = np.arange(len(data))
        bars = ax.bar(x_pos, data, 
                     color=self.colors[:len(data)],
                     edgecolor='black', linewidth=1,
                     yerr=error_bars if error_bars else None,
                     capsize=5, error_kw={'elinewidth': 1.5, 'ecolor': 'black'})
        
        ax.set_xticks(x_pos)
        ax.set_xticklabels(labels, rotation=45, ha='right', fontsize=self.config['fontsize']-1)
        ax.set_ylabel(ylabel, fontsize=self.config['fontsize'])
        
        if title:
            ax.set_title(title, fontsize=self.config['fontsize']+1, fontweight='bold')
        
        # 添加数值标签
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.1f}',
                   ha='center', va='bottom', fontsize=self.config['fontsize']-2)
        
        plt.tight_layout()
        self._save_figure(fig, output_file)
        plt.close()
        
        print(f"✅ 柱状图已保存：{output_file}")
        return output_file
    
    def create_line_chart(self, x_data, y_data_list, labels, output_file, title=None, xlabel='X', ylabel='Y'):
        """
        创建折线图
        
        Args:
            x_data: X 轴数据
            y_data_list: Y 轴数据列表 [[y1_data], [y2_data], ...]
            labels: 图例标签列表
            output_file: 输出文件路径
            title: 图表标题
            xlabel: X 轴标签
            ylabel: Y 轴标签
        """
        fig_width = self.config['width_cm'] / 2.54
        fig_height = self.config['height_cm'] / 2.54 * 0.8
        
        fig, ax = plt.subplots(figsize=(fig_width, fig_height))
        
        for i, y_data in enumerate(y_data_list):
            ax.plot(x_data, y_data, 
                   color=self.colors[i % len(self.colors)],
                   linewidth=2, marker='o', markersize=6,
                   label=labels[i])
        
        ax.set_xlabel(xlabel, fontsize=self.config['fontsize'])
        ax.set_ylabel(ylabel, fontsize=self.config['fontsize'])
        ax.legend(fontsize=self.config['fontsize']-1, loc='best')
        
        if title:
            ax.set_title(title, fontsize=self.config['fontsize']+1, fontweight='bold')
        
        plt.tight_layout()
        self._save_figure(fig, output_file)
        plt.close()
        
        print(f"✅ 折线图已保存：{output_file}")
        return output_file
    
    def create_mechanism_diagram(self, output_file, title='Mechanism Diagram'):
        """
        创建机理示意图（光催化示例）
        
        Args:
            output_file: 输出文件路径
            title: 图表标题
        """
        fig_width = self.config['width_cm'] / 2.54 * 2
        fig_height = self.config['height_cm'] / 2.54
        
        fig, ax = plt.subplots(figsize=(fig_width, fig_height))
        
        # 绘制能带图
        ax.axhline(y=1, xmin=0, xmax=1, color=self.colors[0], linewidth=3, label='Conduction Band')
        ax.fill_between([0, 1], 1, 1.3, alpha=0.3, color=self.colors[0])
        
        ax.axhline(y=0, xmin=0, xmax=1, color=self.colors[3], linewidth=3, label='Valence Band')
        ax.fill_between([0, 1], -0.3, 0, alpha=0.3, color=self.colors[3])
        
        # 禁带宽度标注
        ax.annotate('', xy=(1.1, 0), xytext=(1.1, 1),
                   arrowprops=dict(arrowstyle='<->', linewidth=2, color='black'))
        ax.text(1.15, 0.5, 'Eg', fontsize=self.config['fontsize'], va='center')
        
        # 光激发
        ax.annotate('hν', xy=(0.5, 0.3), xytext=(0.2, -0.2),
                   arrowprops=dict(arrowstyle='->', linewidth=2, color=self.colors[1]),
                   fontsize=self.config['fontsize']+1, color=self.colors[1],
                   fontweight='bold')
        
        # 电子 - 空穴对标注
        ax.text(0.5, 1.15, 'e⁻', fontsize=self.config['fontsize']+2, 
               color=self.colors[0], ha='center', fontweight='bold')
        ax.text(0.5, -0.12, 'h⁺', fontsize=self.config['fontsize']+2, 
               color=self.colors[3], ha='center', fontweight='bold')
        
        # 氧化还原反应
        ax.text(0.1, 1.35, 'O₂ + e⁻ → •O₂⁻', fontsize=self.config['fontsize']-1, 
               color=self.colors[0])
        ax.text(0.1, -0.35, 'H₂O + h⁺ → •OH', fontsize=self.config['fontsize']-1, 
               color=self.colors[3])
        
        ax.set_xlim(-0.1, 1.5)
        ax.set_ylim(-0.5, 1.7)
        ax.axis('off')
        
        if title:
            ax.set_title(title, fontsize=self.config['fontsize']+2, fontweight='bold', pad=20)
        
        plt.tight_layout()
        self._save_figure(fig, output_file)
        plt.close()
        
        print(f"✅ 机理图已保存：{output_file}")
        return output_file
    
    def _save_figure(self, fig, output_file):
        """保存图表"""
        output_path = Path(output_file)
        output_dir = output_path.parent
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # 确定保存参数
        save_kwargs = {
            'dpi': self.config['dpi'],
            'bbox_inches': 'tight',
        }
        
        # 根据格式添加特定参数
        if self.config['format'] == 'tiff':
            save_kwargs['format'] = 'tiff'
            # 移除 compression 参数（新版 matplotlib 不支持）
        elif self.config['format'] == 'pdf':
            save_kwargs['format'] = 'pdf'
        elif self.config['format'] == 'eps':
            save_kwargs['format'] = 'eps'
        elif self.config['format'] == 'png':
            save_kwargs['format'] = 'png'
        
        fig.savefig(output_file, **save_kwargs)
        
        # 打印文件信息
        file_size = output_path.stat().st_size / 1024  # KB
        print(f"   文件大小：{file_size:.1f} KB")
        print(f"   格式：{self.config['format'].upper()}")
        print(f"   分辨率：{self.config['dpi']} DPI")
        print(f"   尺寸：{self.config['width_cm']:.1f} × {self.config['height_cm']:.1f} cm")


def main():
    """命令行入口"""
    parser = argparse.ArgumentParser(
        description='科研图片生成器 - 符合 Elsevier、IEEE、Nature 等期刊标准',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s flowchart -s "步骤 1,步骤 2,步骤 3" -o output.tiff -j elsevier
  %(prog)s bar -d "85,75,92" -l "A,B,C" -o bar_chart.tiff -j ieee
  %(prog)s mechanism -o mechanism.tiff -j nature
        """
    )
    
    parser.add_argument('type', choices=['flowchart', 'bar', 'line', 'mechanism'],
                       help='图片类型')
    parser.add_argument('-o', '--output', required=True, help='输出文件路径')
    parser.add_argument('-j', '--journal', default='elsevier',
                       choices=['elsevier', 'ieee', 'nature', 'science', 'pnas', 'cell', 
                               'acs', 'rsc', 'wiley', 'springer', 'asme', 'aiaa', 
                               'lancet', 'nejm', 'aps', 'aip'],
                       help='目标期刊 (默认：elsevier)')
    parser.add_argument('-p', '--palette', default='nature',
                       choices=['nature', 'science', 'ieee', 'grayscale', 'colorblind', 'material'],
                       help='配色方案 (默认：nature)')
    parser.add_argument('-t', '--title', help='图表标题')
    parser.add_argument('-s', '--steps', help='流程图步骤 (逗号分隔)')
    parser.add_argument('-d', '--data', help='数据 (逗号分隔)')
    parser.add_argument('-l', '--labels', help='标签 (逗号分隔)')
    parser.add_argument('--ylabel', default='Value', help='Y 轴标签')
    parser.add_argument('--orientation', default='horizontal',
                       choices=['horizontal', 'vertical'],
                       help='流程图方向')
    
    args = parser.parse_args()
    
    # 创建生成器
    generator = ScientificFigureGenerator(journal=args.journal, palette=args.palette)
    
    print(f"🎨 科研图片生成器")
    print(f"期刊标准：{args.journal.upper()}")
    print(f"配色方案：{args.palette}")
    print(f"输出文件：{args.output}")
    print()
    
    # 根据类型生成图片
    if args.type == 'flowchart':
        if not args.steps:
            print("❌ 错误：流程图需要提供步骤 (-s)")
            sys.exit(1)
        steps = [s.strip() for s in args.steps.split(',')]
        generator.create_flowchart(steps, args.output, args.orientation, args.title)
    
    elif args.type == 'bar':
        if not args.data or not args.labels:
            print("❌ 错误：柱状图需要提供数据 (-d) 和标签 (-l)")
            sys.exit(1)
        data = [float(x.strip()) for x in args.data.split(',')]
        labels = [l.strip() for l in args.labels.split(',')]
        generator.create_bar_chart(data, labels, args.output, title=args.title, ylabel=args.ylabel)
    
    elif args.type == 'line':
        print("⚠️  折线图功能开发中...")
        sys.exit(1)
    
    elif args.type == 'mechanism':
        generator.create_mechanism_diagram(args.output, args.title or 'Mechanism Diagram')
    
    print()
    print("🎉 图片生成完成！")


if __name__ == '__main__':
    main()
