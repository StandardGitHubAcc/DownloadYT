#https://github.com/JuanBindez/pytubefix/issues/542
#https://github.com/yt-dlp/yt-dlp
#^ something to look into

#https://geekyhumans.com/download-youtube-videos-using-python/
#https://pytubefix.readthedocs.io/en/latest/user/quickstart.html

# run following command in PowerShell or Command Prompt to install:
#  pip install pytubefix


#https://github.com/JuanBindez/pytubefix
#pytube wasn't working so using pytubefix instead, which is the same thing but kept up to date
from pytubefix import YouTube #from pytube import YouTube
from pytubefix import Playlist

# hopefully this will keep the program working for longer
import subprocess
subprocess.run(["pip", "install", "--upgrade", "pytubefix", "--quiet", "--quiet"])

def doDownload(inputUrl, isVideo, saveAsMP4, savePath, title="", keepPlaylistOrder=False):
    print(f"inputUrl: {inputUrl}\nisVideo: {isVideo}\nsaveAsMP4: {saveAsMP4}\nsavePath: {savePath}\ntitle: {title}\nkeepPlaylistOrder: {keepPlaylistOrder}")
    videoList = []
    n = 1


    if isVideo:
        videoList = [inputUrl]
    else:
        videoList = Playlist(inputUrl).video_urls

    for url in videoList:

        yt_video = YouTube(url)
        yt_title = yt_video.title
        print("Downloading",yt_title)

        saveName = yt_title
        if isVideo and len(title) > 0 and title != yt_title:
            saveName = title
        elif keepPlaylistOrder:
            saveName = f"{n}_{yt_title}"

        if saveAsMP4 == True:
            stream = yt_video.streams.get_highest_resolution()
            stream.download(output_path=savePath, filename=saveName + ".mp4")

        else:

            stream = yt_video.streams.filter(only_audio=True).first() # downloads as a .m4a file, which appears to just be audio
            #print(stream.bitrate)
            #print(yt_video.length)
            # Downloading as m4a then converting to mp3:
            #   the resulting mp3 is slightly longer than the actual song (song is 2:57, mp3 is 3:01)
            #   the resulting mp3 is larger (2.69 MB)
            #   in the properties of the mp3, all the correct information is listed (i.e. length, bitrate, etc)
            # Downloading as mp3
            #   is the same length as the song
            #   is smaller (1.02 MB)
            #   doesn't have anything listed in the properties (length, bitrate, etc. are blank)

            #stream.download(output_path=savePath, filename=saveName + ".m4a")
            stream.download(output_path=savePath, filename=saveName + ".mp3")

        n += 1
        print("Done")

    return True

# works
#doDownload(r"https://www.youtube.com/watch?v=-J2rSm8K9_Y", True, True, r"C:/Users/Michael_G/Downloads/New folder/", "Dominic Fike - Babydoll (Lyrics)")
#doDownload(r"https://www.youtube.com/watch?v=-J2rSm8K9_Y", True, False, r"C:/Users/Michael_G/Downloads/New folder/", "test1")
#doDownload(r"https://www.youtube.com/playlist?list=PLk-_ZH2PLUjDxolp__2NIm43WcywGme2Y", False, False, r"C:/Users/Michael_G/Downloads/New folder", keepPlaylistOrder=True)