# AniPackage

> **简体中文** | **English** — Dual-language documentation

---

[中文文档](#中文文档) | [English Documentation](#english-documentation)

---

<a id="中文文档"></a>

简单的图形化 Python pip 包安装工具，基于 customtkinter 制作。可以输入包名快速执行 pip install，也支持一键升级 pip。

## 功能

- 图形界面输入 Python 包名，一键执行 `pip install`
- 一键升级 pip
- 使用 customtkinter 现代美观 UI

## 依赖

需要预先安装依赖库：

```
pip install customtkinter termcolor
```

## 运行方式

```
python main.py
```

## 使用说明

1. 在输入框填入需要安装的 Python 包名称
2. 点击 **Install** 按钮执行安装
3. 点击 **Upgrade Pip** 按钮升级本地 pip

    > 注意：程序调用系统 `python` 的 pip，需要确保环境变量中 python 可用。安装输出会在控制台显示。

## 已知注意事项

1. 安装进度只会输出在终端，GUI 界面不会展示进度条
2. 请勿在输入框中输入恶意指令
3. 异常捕获仅捕获调用异常，pip 本身的报错会直接打印控制台，不会弹窗提示

## 下载使用（普通用户）

从 [Releases](../../releases) 下载对应文件（v0.1 正式版，支持 Windows / macOS / Linux）：

- `AniPackage-v0.1-Windows-Installer.exe` - Windows 安装版
- `AniPackage-v0.1-Windows-Portable.exe` - Windows 绿色版，无需安装
- `AniPackage-v0.1-MacOS.dmg` - MacOS 安装版
- `AniPackage-v0.1-LinuxOrMacOS.zip` - Linux / MacOS 绿色版，无需安装
- `InstallDependencies.bat` - Windows 一键安装依赖
- `install_dependencies.sh` - Linux / MacOS 一键安装依赖

## 许可证

MIT License

## 贡献者

- 制作：@adksetup
- 调试：@gibsonchan-5

---

<a id="english-documentation"></a>

A simple graphical Python pip package installer built with customtkinter. Type a package name to run `pip install` instantly, with one-click pip upgrade.

## Features

- Graphical interface for entering Python package names, one-click `pip install`
- One-click pip upgrade
- Modern, clean UI built with customtkinter

## Dependencies

Install the required libraries first:

```
pip install customtkinter termcolor
```

## Run from Source

```
python main.py
```

## Usage

1. Enter the name of the Python package you want to install
2. Click the **Install** button to install it
3. Click the **Upgrade Pip** button to upgrade your local pip

    > Note: The program calls the pip of the system `python` — make sure Python is available in your PATH. Installation output is shown in the console.

## Known Limitations

1. Installation progress is only shown in the terminal; the GUI does not display a progress bar
2. Do not enter malicious commands in the input box
3. Only call exceptions are caught — errors from pip itself are printed directly to the console without a popup

## Download & Use (Regular Users)

Download the appropriate file from [Releases](../../releases) (v0.1 stable, available for Windows / macOS / Linux):

- `AniPackage-v0.1-Windows-Installer.exe` — Windows installer
- `AniPackage-v0.1-Windows-Portable.exe` — Windows portable build, no installation required
- `AniPackage-v0.1-MacOS.dmg` - MacOS installer
- `AniPackage-v0.1-LinuxOrMacOS.zip` - Linux / MacOS portable build, no installation required
- `InstallDependencies.bat` - one-click dependency installer for Windows
- `install_dependencies.sh` - one-click dependency installer for MacOS and Linux 

## License

MIT License

## Contributors

- Built by @adksetup
- Debugged by @gibsonchan-5
