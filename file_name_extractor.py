#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文件名提取工具
支持拖放文件/文件夹并提取名称，一键复制到剪贴板
"""

import os
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from tkinterdnd2 import DND_FILES, TkinterDnD


class FileNameExtractorApp:
    """文件名提取工具主应用"""

    def __init__(self, root):
        self.root = root
        self.root.title("文件名提取工具")
        self.root.geometry("600x500")
        self.root.minsize(400, 300)

        # 存储文件名的集合（自动去重）
        self.file_names = set()

        # 设置样式
        self.setup_styles()

        # 创建界面
        self.create_widgets()

        # 绑定拖放事件
        self.setup_drag_drop()

    def setup_styles(self):
        """设置界面样式"""
        style = ttk.Style()
        style.theme_use('clam')

    def create_widgets(self):
        """创建界面组件"""
        # 标题
        title_frame = ttk.Frame(self.root, padding="10")
        title_frame.pack(fill=tk.X)

        title_label = ttk.Label(
            title_frame,
            text="📁 文件名提取工具",
            font=("Microsoft YaHei UI", 16, "bold")
        )
        title_label.pack()

        # 拖放区域
        drop_frame = ttk.LabelFrame(
            self.root,
            text="📥 拖放区域 - 将文件或文件夹拖放到此处",
            padding="20"
        )
        drop_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # 拖放提示标签
        self.drop_label = tk.Label(
            drop_frame,
            text="将文件或文件夹拖放到这里\n支持多选",
            font=("Microsoft YaHei UI", 12),
            bg="#f0f0f0",
            fg="#666",
            relief=tk.RIDGE,
            borderwidth=2,
            cursor="hand2"
        )
        self.drop_label.pack(fill=tk.BOTH, expand=True)

        # 文件名列表区域
        list_frame = ttk.LabelFrame(
            self.root,
            text="📝 已添加的文件名",
            padding="10"
        )
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

        # 使用 ScrolledText 显示文件名列表
        self.text_area = scrolledtext.ScrolledText(
            list_frame,
            height=10,
            font=("Consolas", 10),
            wrap=tk.WORD,
            state=tk.DISABLED
        )
        self.text_area.pack(fill=tk.BOTH, expand=True)

        # 按钮区域
        button_frame = ttk.Frame(self.root, padding="10")
        button_frame.pack(fill=tk.X)

        # 复制按钮
        self.copy_button = ttk.Button(
            button_frame,
            text="📋 复制所有名字",
            command=self.copy_names,
            state=tk.DISABLED
        )
        self.copy_button.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)

        # 清空按钮
        self.clear_button = ttk.Button(
            button_frame,
            text="🗑️ 清空列表",
            command=self.clear_names,
            state=tk.DISABLED
        )
        self.clear_button.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)

        # 计数标签
        self.count_label = ttk.Label(
            button_frame,
            text="共 0 个文件/文件夹",
            font=("Microsoft YaHei UI", 9)
        )
        self.count_label.pack(side=tk.LEFT, padx=10)

    def setup_drag_drop(self):
        """设置拖放功能"""
        self.drop_label.drop_target_register(DND_FILES)
        self.drop_label.dnd_bind('<<Drop>>', self.on_drop)
        self.drop_label.dnd_bind('<<DragEnter>>', self.on_drag_enter)
        self.drop_label.dnd_bind('<<DragLeave>>', self.on_drag_leave)

    def on_drag_enter(self, event):
        """鼠标拖入时的视觉反馈"""
        self.drop_label.config(bg="#e3f2fd", fg="#1976d2")

    def on_drag_leave(self, event):
        """鼠标拖出时恢复原样"""
        self.drop_label.config(bg="#f0f0f0", fg="#666")

    def on_drop(self, event):
        """处理拖放事件"""
        # 恢复原样
        self.drop_label.config(bg="#f0f0f0", fg="#666")

        # 获取拖放的文件路径
        files = self.parse_drop_files(event.data)

        # 添加文件名到集合
        added_count = 0
        for file_path in files:
            if os.path.exists(file_path):
                file_name = os.path.basename(file_path)
                if file_name not in self.file_names:
                    self.file_names.add(file_name)
                    added_count += 1

        # 更新显示
        self.update_display()

        # 显示提示
        if added_count > 0:
            messagebox.showinfo(
                "添加成功",
                f"成功添加 {added_count} 个文件/文件夹名称"
            )
        else:
            messagebox.showinfo(
                "提示",
                "所有文件/文件夹名称已存在，未添加新项目"
            )

    def parse_drop_files(self, data):
        """解析拖放的文件路径"""
        # Windows 下文件路径可能用大括号包裹
        files = []
        if data.startswith('{'):
            # 处理多个文件路径的情况
            data = data.strip('{}')
            parts = data.split('} {')
            files = [part.strip() for part in parts]
        else:
            # 单个文件或空格分隔的多个文件
            files = data.split()

        return [f.strip('{}').strip() for f in files]

    def update_display(self):
        """更新显示的文件名列表"""
        # 清空文本区域
        self.text_area.config(state=tk.NORMAL)
        self.text_area.delete(1.0, tk.END)

        # 插入排序后的文件名
        if self.file_names:
            sorted_names = sorted(self.file_names)
            self.text_area.insert(1.0, '\n'.join(sorted_names))
            self.copy_button.config(state=tk.NORMAL)
            self.clear_button.config(state=tk.NORMAL)
        else:
            self.copy_button.config(state=tk.DISABLED)
            self.clear_button.config(state=tk.DISABLED)

        self.text_area.config(state=tk.DISABLED)

        # 更新计数
        count = len(self.file_names)
        self.count_label.config(text=f"共 {count} 个文件/文件夹")

    def copy_names(self):
        """复制所有文件名到剪贴板"""
        if not self.file_names:
            messagebox.showwarning("警告", "没有可复制的文件名")
            return

        # 按排序后的顺序复制
        sorted_names = sorted(self.file_names)
        text_to_copy = '\n'.join(sorted_names)

        # 复制到剪贴板
        self.root.clipboard_clear()
        self.root.clipboard_append(text_to_copy)
        self.root.update()

        # 显示成功提示
        messagebox.showinfo(
            "复制成功",
            f"已复制 {len(self.file_names)} 个文件/文件夹名称到剪贴板"
        )

    def clear_names(self):
        """清空所有文件名"""
        if not self.file_names:
            return

        result = messagebox.askyesno(
            "确认清空",
            f"确定要清空 {len(self.file_names)} 个文件/文件夹名称吗？"
        )

        if result:
            self.file_names.clear()
            self.update_display()
            messagebox.showinfo("清空成功", "已清空所有文件/文件夹名称")


def main():
    """主函数"""
    root = TkinterDnD.Tk()
    app = FileNameExtractorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
