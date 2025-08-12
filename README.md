# YouTube视频下载器

一个使用Python编写的YouTube视频下载工具，支持高清视频下载并自动合并音视频流。

## 功能特点
- 自动检测并获取FFmpeg路径，无需手动配置
- 支持高清视频下载（最高1080p）
- 自动合并视频和音频流
- 文件命名使用视频ID，避免标题特殊字符问题
- 中英文双语提示

## 安装步骤

### 前提条件
- Python 3.6+ 
- FFmpeg（程序会自动检测，如未找到需手动安装并配置环境变量）

### 安装方法
1. 克隆本仓库
```bash
https://github.com/你的用户名/你的仓库名.git
cd youtube_downloader
```

2. 创建并激活虚拟环境
```bash
python -m venv venv
# Windows激活
venv\Scripts\activate
# macOS/Linux激活
source venv/bin/activate
```

3. 安装依赖
```bash
pip install yt-dlp imageio-ffmpeg
```

## 使用方法
1. 运行程序
```bash
python youtube_downloader.py
```

2. 按照提示输入YouTube视频URL和保存路径

## 注意事项
- 请遵守YouTube的服务条款，仅下载有版权或允许下载的视频
- 本工具仅用于学习交流，请勿用于商业用途

## 许可证
[MIT](LICENSE)