import yt_dlp

# URL of the video
video_url = "https://www.youtube.com/watch?v=kfiRJEbCbNs"

# Options for yt-dlp
ydl_opts = {
    'format': 'best',  # download best quality video
    'outtmpl': '%(title)s.%(ext)s',  # save as the video title
}

# Download the video
with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([video_url])

print