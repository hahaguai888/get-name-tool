# 文件名提取工具

一个简单实用的桌面工具，用于快速提取文件和文件夹的名称。

## 功能特点

- 📁 支持拖放文件和文件夹到窗口
- 📝 支持多选拖放
- 📋 一键复制所有文件名到剪贴板
- 🔄 自动去重，避免重复添加
- 🗑️ 清空列表功能
- 💡 拖放时的视觉反馈
- ✅ 复制成功提示

## 安装依赖

1. 确保已安装 Python 3.6 或更高版本

2. 安装依赖库：

```bash
pip install -r requirements.txt
```

或者直接安装：

```bash
pip install tkinterdnd2
```

## 使用方法

1. 运行程序：

```bash
python file_name_extractor.py
```

2. 将文件或文件夹拖放到窗口的拖放区域

3. 点击"📋 复制所有名字"按钮，文件名会被复制到剪贴板

4. 在任何地方粘贴（Ctrl+V）即可使用

## 输出格式

文件名按每行一个的格式输出：

```
file1.txt
file2.jpg
folder1
```

## 打包成 exe（推荐）

如果您想要独立的 exe 文件，无需 Python 环境：

### 手动打包

```bash
pip install -r requirements.txt
pyinstaller --name=文件名提取工具 --onefile --windowed --clean file_name_extractor.py
```

# 打包说明

将 Python 应用打包成独立的 exe 可执行文件。

## 方法一：手动打包

### 步骤

1. **安装依赖**

```bash
pip install -r requirements.txt
```

2. **运行打包命令**

```bash
pyinstaller --name=文件名提取工具 --onefile --windowed --clean --noconfirm file_name_extractor.py
```

3. **获取 exe 文件**
   - 在 `dist` 目录下找到生成的 exe 文件

---

## 方法二：使用 Python 打包脚本

### 步骤

1. **安装依赖**

```bash
pip install -r requirements.txt
```

2. **运行打包脚本**

```bash
python build_exe.py
```

3. **按提示操作**
   - 脚本会引导你完成打包过程

---

## PyInstaller 参数说明

- `--name=文件名提取工具`: 指定输出的 exe 文件名
- `--onefile`: 打包成单个 exe 文件（不是文件夹）
- `--windowed`: 不显示控制台窗口（GUI 应用）
- `--clean`: 清理临时文件
- `--noconfirm`: 覆盖之前的构建，不需要确认

## 可选参数

如果你想添加自定义图标：

```bash
pyinstaller --name=文件名提取工具 --onefile --windowed --icon=icon.ico file_name_extractor.py
```

（需要先准备一个 `icon.ico` 图标文件）

---

## 注意事项

1. **第一次打包**
   - 首次打包时需要下载依赖，可能需要较长时间
   - 确保网络连接正常

2. **杀毒软件**
   - 某些杀毒软件可能会误报，这是正常现象
   - 可以添加信任或暂时关闭杀毒软件

3. **文件大小**
   - 打包后的 exe 文件大小约 20-30 MB
   - 这是因为包含了 Python 解释器和所有依赖库

4. **运行环境**
   - 打包后的 exe 可以在没有 Python 环境的 Windows 系统上运行
   - 无需安装任何依赖

5. **更新程序**
   - 如果修改了源代码，需要重新打包

---

## 打包后的目录结构

```
get-name-tool/
├── dist/
│   └── 文件名提取工具.exe    <- 这是最终的可执行文件
├── build/                     <- 临时文件（可删除）
├── file_name_extractor.py
├── build_exe.py
├── requirements.txt
└── README.md
```

---

## 常见问题

### Q: 打包失败，提示找不到模块？

A: 确保所有依赖都已安装：`pip install -r requirements.txt`

### Q: exe 文件无法运行？

A: 检查是否被杀毒软件拦截，尝试添加到信任列表

### Q: 想要缩小 exe 文件大小？

A: 可以使用 `--onedir` 替代 `--onefile`，会生成一个包含多个文件的文件夹，体积更小但需要保持文件夹结构

### Q: 想要添加自定义图标？

A: 准备一个 `.ico` 格式的图标文件，然后使用 `--icon=your_icon.ico` 参数

---

## 分发说明

打包完成后，您只需要分发 `dist` 目录下的 `文件名提取工具.exe` 文件即可。

用户双击即可运行，无需安装任何环境。

## 注意事项

- 程序会自动提取文件/文件夹的基本名称（不包含路径）
- 重复的名称不会被重复添加
- 支持 Windows、macOS 和 Linux 系统
