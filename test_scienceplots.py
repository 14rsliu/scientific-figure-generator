#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试 SciencePlots 是否正常工作
生成 Nature/Science 风格的示例图表
"""

import matplotlib.pyplot as plt
import numpy as np

# 尝试导入 SciencePlots
try:
    import scienceplots
    HAS_SCIENCEPLOTS = True
    print("✅ SciencePlots 已安装")
except ImportError:
    HAS_SCIENCEPLOTS = False
    print("❌ SciencePlots 未安装")

def test_nature_style():
    """测试 Nature 风格"""
    print("\n🎨 生成 Nature 风格图表...")
    
    if HAS_SCIENCEPLOTS:
        plt.style.use(['science', 'nature', 'no-latex'])  # 不使用 LaTeX
    else:
        # 手动设置 Nature 风格
        plt.rcParams['font.family'] = 'Arial'
        plt.rcParams['font.size'] = 9
    
    # 生成示例数据
    x = np.linspace(0, 10, 100)
    y1 = np.sin(x)
    y2 = np.cos(x)
    
    fig, ax = plt.subplots(figsize=(8.6/2.54*2, 8.6/2.54))  # Nature 双栏宽度
    
    ax.plot(x, y1, linewidth=2, label='sin(x)')
    ax.plot(x, y2, linewidth=2, label='cos(x)')
    
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    ax.legend()
    ax.set_title('Nature Style', fontsize=12, fontweight='bold')
    
    # 保存
    plt.savefig('test_nature.tiff', dpi=300, bbox_inches='tight')
    plt.close()
    
    print("✅ Nature 风格图表已保存：test_nature.tiff")

def test_science_style():
    """测试 Science 风格"""
    print("\n🎨 生成 Science 风格图表...")
    
    if HAS_SCIENCEPLOTS:
        plt.style.use(['science', 'bright', 'no-latex'])
    else:
        plt.rcParams['font.family'] = 'Helvetica'
    
    # 生成柱状图数据
    categories = ['A', 'B', 'C', 'D', 'E']
    values = [75, 82, 68, 91, 85]
    
    fig, ax = plt.subplots(figsize=(8.6/2.54, 8.6/2.54*0.8))
    
    colors = ['#0072B2', '#D55E00', '#009E73', '#CC79A7', '#F0E442']
    bars = ax.bar(categories, values, color=colors, edgecolor='black', linewidth=1)
    
    ax.set_ylabel('Value')
    ax.set_title('Science Style', fontsize=12, fontweight='bold')
    
    # 添加数值标签
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
               f'{height}', ha='center', va='bottom', fontsize=8)
    
    plt.savefig('test_science.tiff', dpi=300, bbox_inches='tight')
    plt.close()
    
    print("✅ Science 风格图表已保存：test_science.tiff")

def test_ieee_style():
    """测试 IEEE 风格"""
    print("\n🎨 生成 IEEE 风格图表...")
    
    if HAS_SCIENCEPLOTS:
        plt.style.use(['ieee', 'no-latex'])
    else:
        plt.rcParams['font.family'] = 'Times New Roman'
    
    # 生成折线图数据
    x = np.arange(0, 10, 1)
    y1 = np.random.rand(10) * 100
    y2 = np.random.rand(10) * 100
    
    fig, ax = plt.subplots(figsize=(8.8/2.54, 8.8/2.54*0.8))
    
    ax.plot(x, y1, 'o-', linewidth=2, label='Method A', markersize=6)
    ax.plot(x, y2, 's-', linewidth=2, label='Method B', markersize=6)
    
    ax.set_xlabel('Iteration')
    ax.set_ylabel('Accuracy (%)')
    ax.legend()
    ax.grid(True, alpha=0.3)
    ax.set_title('IEEE Style', fontsize=11, fontweight='bold')
    
    plt.savefig('test_ieee.tiff', dpi=300, bbox_inches='tight')
    plt.close()
    
    print("✅ IEEE 风格图表已保存：test_ieee.tiff")

def test_all_styles():
    """测试所有可用样式"""
    print("\n🎨 测试所有 SciencePlots 样式...")
    
    if not HAS_SCIENCEPLOTS:
        print("⚠️  SciencePlots 未安装，跳过样式测试")
        return
    
    styles_to_test = [
        'science',
        'nature',
        'ieee',
        'bright',
        'vibrant',
        'muted',
        'dark',
        'grid'
    ]
    
    x = np.linspace(0, 10, 50)
    y = np.sin(x)
    
    for style in styles_to_test:
        try:
            plt.style.use(['science', style, 'no-latex'])
            
            fig, ax = plt.subplots(figsize=(4, 3))
            ax.plot(x, y)
            ax.set_title(f'Style: {style}', fontsize=10)
            
            plt.savefig(f'test_style_{style}.png', dpi=150, bbox_inches='tight')
            plt.close()
            
            print(f"  ✅ {style}: test_style_{style}.png")
        except Exception as e:
            print(f"  ⚠️  {style}: 失败 - {e}")
    
    print("\n✅ 所有样式测试完成！")

def main():
    """主函数"""
    print("=" * 60)
    print("🧪 SciencePlots 测试脚本")
    print("=" * 60)
    
    print(f"\n📊 安装状态:")
    print(f"  SciencePlots: {'✅ 已安装' if HAS_SCIENCEPLOTS else '❌ 未安装'}")
    
    print("\n" + "=" * 60)
    print("开始生成测试图表...")
    print("=" * 60)
    
    # 测试不同风格
    test_nature_style()
    test_science_style()
    test_ieee_style()
    test_all_styles()
    
    print("\n" + "=" * 60)
    print("🎉 所有测试完成！")
    print("=" * 60)
    
    print("\n📁 生成的文件:")
    print("  - test_nature.tiff (Nature 风格)")
    print("  - test_science.tiff (Science 风格)")
    print("  - test_ieee.tiff (IEEE 风格)")
    print("  - test_style_*.png (各种样式)")
    
    print("\n💡 提示:")
    print("  查看生成的文件：ls -lh test_*.tiff test_*.png")
    print("  使用图片查看器打开查看效果")

if __name__ == '__main__':
    main()
