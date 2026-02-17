#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
打包脚本 - 使用 PyInstaller 将应用打包成 exe
"""

import os
import sys
import shutil
import subprocess


def clean_build_dirs():
    """清理之前的构建目录"""
    dirs_to_clean = ['build', 'dist', '__pycache__']
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            print(f"正在清理 {dir_name} 目录...")
            shutil.rmtree(dir_name)

    # 删除 .spec 文件
    spec_files = [f for f in os.listdir('.') if f.endswith('.spec')]
    for spec_file in spec_files:
        print(f"正在删除 {spec_file}...")
        os.remove(spec_file)


def build_exe():
    """使用 PyInstaller 构建 exe"""
    print("\n" + "="*50)
    print("开始打包应用程序...")
    print("="*50 + "\n")

    # PyInstaller 命令参数
    cmd = [
        'pyinstaller',
        '--name=文件名提取工具',           # 输出文件名
        '--onefile',                        # 打包成单个文件
        '--windowed',                       # 不显示控制台窗口
        '--clean',                          # 清理临时文件
        '--noconfirm',                      # 不需要确认
        # 添加数据文件（如果有图标等资源）
        # '--add-data=icon.ico;.',
        # '--icon=icon.ico',
        'file_name_extractor.py'
    ]

    try:
        # 执行打包命令
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(result.stdout)

        print("\n" + "="*50)
        print("打包成功！")
        print("="*50)
        print(f"\n可执行文件位置: {os.path.abspath('dist/文件名提取工具.exe')}")
        print("\n您可以在 'dist' 目录中找到生成的 exe 文件。")

    except subprocess.CalledProcessError as e:
        print("\n打包失败！")
        print(f"错误信息: {e.stderr}")
        sys.exit(1)


def main():
    """主函数"""
    print("文件名提取工具 - 打包脚本")
    print("="*50)

    # 检查是否安装了 PyInstaller
    try:
        subprocess.run(['pyinstaller', '--version'],
                      capture_output=True,
                      check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("\n错误: 未检测到 PyInstaller")
        print("请先安装: pip install pyinstaller")
        sys.exit(1)

    # 清理旧的构建文件
    response = input("\n是否清理之前的构建目录？(y/n，默认 y): ").strip().lower()
    if response in ['', 'y', 'yes']:
        clean_build_dirs()

    # 开始打包
    build_exe()

    # 询问是否清理构建临时文件
    response = input("\n是否清理构建临时文件（保留 dist 目录）？(y/n，默认 y): ").strip().lower()
    if response in ['', 'y', 'yes']:
        if os.path.exists('build'):
            shutil.rmtree('build')
        spec_files = [f for f in os.listdir('.') if f.endswith('.spec')]
        for spec_file in spec_files:
            os.remove(spec_file)
        print("已清理临时文件")


if __name__ == "__main__":
    main()
