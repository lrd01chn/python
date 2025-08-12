# 导入必要的库
# Import necessary libraries
import os
import yt_dlp
import imageio_ffmpeg

# 获取FFmpeg可执行文件路径
# Get FFmpeg executable path
def get_ffmpeg_path():
    # 尝试从imageio-ffmpeg获取路径
    # Try to get path from imageio-ffmpeg
    try:
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        pass
    
    # 从环境变量获取
    # Get from environment variable
    ffmpeg_path = os.environ.get('FFMPEG_PATH')
    if ffmpeg_path and os.path.exists(ffmpeg_path):
        return ffmpeg_path
    
    # 检查常见安装路径
    # Check common installation paths
    common_paths = [
        'C:\\Program Files\\ffmpeg\\bin\\ffmpeg.exe',
        'C:\\Program Files (x86)\\ffmpeg\\bin\\ffmpeg.exe',
        os.path.expanduser('~\\AppData\\Local\\ffmpeg\\bin\\ffmpeg.exe')
    ]
    for path in common_paths:
        if os.path.exists(path):
            return path
    
    # 如果找不到，提示用户
    # If not found, prompt user
    print("无法找到ffmpeg。请安装ffmpeg并设置FFMPEG_PATH环境变量。")
    print("Could not find ffmpeg. Please install ffmpeg and set FFMPEG_PATH environment variable.")
    print("下载链接: https://ffmpeg.org/download.html")
    print("Download link: https://ffmpeg.org/download.html")
    return None

# 使用yt-dlp结合FFmpeg下载并合并YouTube视频
# Download and merge YouTube videos using yt-dlp with FFmpeg
def download_youtube_video(url, output_path='./downloads'):
    # 获取FFmpeg路径
    # Get FFmpeg path
    ffmpeg_path = get_ffmpeg_path()
    if not ffmpeg_path:
        return
    
    # 创建输出目录
    # Create output directory
    os.makedirs(output_path, exist_ok=True)
    
    # 配置yt-dlp选项
    # Configure yt-dlp options
    ydl_opts = {
        # 优先选择1080p及以上的MP4视频和M4A音频，或最佳MP4格式
        # Prefer 1080p+ MP4 video and M4A audio, or best MP4 format
        'format': 'bestvideo[height>=1080][ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]',
        # 输出文件名格式：视频ID.扩展名
        # Output filename format: video ID.extension
        'outtmpl': os.path.join(output_path, '%(id)s.%(ext)s'),
        # 设置FFmpeg位置
        # Set FFmpeg location
        'ffmpeg_location': ffmpeg_path,
        # 合并输出格式为MP4
        # Merge output format as MP4
        'merge_output_format': 'mp4',
        # 静默模式，不输出额外信息
        # Quiet mode, no extra output
        'quiet': True,
        'no_warnings': True
    }
    
    print(f"开始下载: {url}")
    print(f"Starting download: {url}")
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print(f"下载完成！文件保存至: {os.path.abspath(output_path)}")
        print(f"Download completed! File saved to: {os.path.abspath(output_path)}")
    except Exception as e:
        print(f"下载失败: {str(e)}")
        print(f"Download failed: {str(e)}")

# 主程序入口
# Main program entry
if __name__ == "__main__":
    print("=== YouTube视频下载器 ===")
    print("=== YouTube Video Downloader ===")
    video_url = input("请输入YouTube视频URL (Please enter YouTube video URL): ").strip()
    if not video_url:
        print("错误: URL不能为空")
        print("Error: URL cannot be empty")
        exit(1)
    download_path = input("请输入保存路径(默认为./downloads) (Please enter save path (default: ./downloads)): ").strip() or "./downloads"
    download_youtube_video(video_url, download_path)