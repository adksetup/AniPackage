# AniPackage
简单的图形化 Python pip 包安装工具，基于 customtkinter 制作。可以输入包名快速执行 pip install，也支持一键升级 pip。

## 功能

- 图形界面输入 Python 包名，一键执行 `pip install`
- 一键升级 pip
- 使用 customtkinter 现代美观UI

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
    
    > ⚠️ 注意：程序调用系统 `python.exe` 的 pip，需要确保环境变量中 python 可用。安装输出会在控制台显示。

## 已知注意事项

1. 仅适配 Windows，MacOS / Linux 版本会在之后的正式版v0.1推出
2. 安装进度只会输出在终端，GUI界面不会展示进度条
3. 没有对输入包名做过滤，请勿输入恶意指令（shell=True 存在命令注入风险）
4. 异常捕获仅捕获调用异常，pip 本身的报错会直接打印控制台，不会弹窗提示

## 改进建议（可选）

- 将 subprocess.run 的 `shell=True` 关闭，改用参数列表传参，规避命令注入
- 在GUI增加状态标签，展示安装成功/失败信息
- 增加卸载包功能
- 跨平台自动识别 python/python3 命令

## 许可证
MIT License

## 贡献者
- 制作：@adksetup
- 调试：@gibsonchan-5