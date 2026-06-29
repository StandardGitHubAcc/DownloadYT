#https://github.com/JuanBindez/pytubefix/issues/542
#https://github.com/yt-dlp/yt-dlp
#^ something to look into

#https://geekyhumans.com/download-youtube-videos-using-python/
#https://pytubefix.readthedocs.io/en/latest/user/quickstart.html

# run following command in PowerShell or Command Prompt to install:
#  pip install pytubefix
#  pip install pydub

#https://github.com/JuanBindez/pytubefix
#pytube wasn't working so using pytubefix instead, which is the same thing but kept up to date
from pytubefix import YouTube #from pytube import YouTube
from pytubefix import Playlist

#https://stackoverflow.com/questions/38110384/convert-any-audio-file-to-mp3-with-python
#https://stackoverflow.com/questions/1246131/python-library-for-converting-files-to-mp3-and-setting-their-quality?rq=1
#from pydub import AudioSegment # needs python 3.12.5 in order to work
# if using python 3.13+, need to also run  pip install audioop-lts

import os

'''
def doDownload(inputUrl, isVideo, saveAsMP4, savePath, title):
    videoList = []

    if isVideo:
        videoList = [inputUrl]
    else:
        videoList = Playlist(inputUrl).video_urls

    for url in videoList:
        
        yt_video = YouTube(url)

        # I don't remember what the .replace(":", "") is for. My notes say that OneRepublic - Counting Stars 
        #   throws an error if this is used, but in my recent testing everything is fine
        #title = yt_video.title.encode("ascii", "ignore").decode("ascii").replace(":", "")
        #title = yt_video.title
        print("Downloading", title)
        #print(savePath)
        

        if saveAsMP4 == True:
            stream = yt_video.streams.get_highest_resolution()
            stream.download()
        
        else:
            my_video = yt_video.streams.filter(only_audio=True).first() # downloads as a .m4a file, which appears to just be audio
            outputFile = my_video.download(savePath)

            #https://stackoverflow.com/questions/55348346/how-do-i-rename-the-downloaded-file-from-pytube-automatically
            #os.rename(outputFile, savePath + "\\" + title + ".m4a")
            # The program seems to work no matter what the title is, but if there is an issue,
            #   then uncomment this line above and the line above "title = yt_video.title" and comment out "title = yt_video.title"
            #   Together, those lines will remove most non-standard characters

            AudioSegment.from_file(savePath + "\\" + title + ".m4a").export(savePath + "\\" + title + ".mp3", format="mp3") # converts the .m4a file to .mp3
            #AudioSegment.from_file(savePath + "\\" + title + ".m4a").export(savePath + "\\" + title + ".mp3", format="mp3", bitrate="128k", parameters=['-ar', '44100']) # parameters=['-ar', '44100'] is setting the frequency to 44.1kHz
            os.remove(savePath + "\\" + title + ".m4a") # gets rid of the .m4a file
'''

def doDownload(inputUrl, isVideo, saveAsMP4, savePath, title="", keepPlaylistOrder=False):
    print(f"inputUrl: {inputUrl}\nisVideo: {isVideo}\nsaveAsMP4: {saveAsMP4}\nsavePath: {savePath}\ntitle: {title}\nkeepPlaylistOrder: {keepPlaylistOrder}")
    videoList = []
    n = 1
    #ext = ".mp4"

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
            # stream.download skips files that already exist
            # doing this check in mp4 doesn't help anything, but with mp3 it will prevent the audiosegment stuff from running, which might be good?
            # if os.path.exists(os.path.join(savePath, f"{saveName}.mp4")):
            #     n += 1
            #     continue

            stream = yt_video.streams.get_highest_resolution()
            stream.download(output_path=savePath, filename=saveName + ".mp4")

            #if isVideo and len(title) > 0 and yt_title != title:
            #    os.rename(f"{yt_title}.mp4", f"{title}.mp4")
            #elif keepPlaylistOrder:
            #if keepPlaylistOrder: # isVideo will always be false
            #    os.rename(os.path.join(savePath,f"{yt_title}.mp4"), os.path.join(savePath,f"{n}_{yt_title}.mp4"))
        
        else:
            # if os.path.exists(os.path.join(savePath, f"{saveName}.mp3")):
            #     n += 1
            #     continue

            stream = yt_video.streams.filter(only_audio=True).first() # downloads as a .m4a file, which appears to just be audio
            print(stream.bitrate)
            print(yt_video.length)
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

            #https://stackoverflow.com/questions/55348346/how-do-i-rename-the-downloaded-file-from-pytube-automatically
            #os.rename(outputFile, savePath + "\\" + title + ".m4a")
            # The program seems to work no matter what the title is, but if there is an issue,
            #   then uncomment this line above and the line above "title = yt_video.title" and comment out "title = yt_video.title"
            #   Together, those lines will remove most non-standard characters

            
            # AudioSegment.from_file(os.path.join(savePath, f"{saveName}.m4a")).export(os.path.join(savePath, f"{saveName}.mp3"), format="mp3") # converts the .m4a file to .mp3
            # #AudioSegment.from_file(savePath + "\\" + title + ".m4a").export(savePath + "\\" + title + ".mp3", format="mp3", bitrate="128k", parameters=['-ar', '44100']) # parameters=['-ar', '44100'] is setting the frequency to 44.1kHz
            # os.remove(os.path.join(savePath, f"{saveName}.m4a")) # gets rid of the .m4a file

            #if isVideo and len(title) > 0 and yt_title != title:
            #    os.rename(f"{yt_title}.mp3", f"{title}.mp3")
            #elif keepPlaylistOrder:

            #ext = ".mp3"

            # if keepPlaylistOrder: # isVideo will always be false
            #     os.rename(os.path.join(savePath,f"{yt_title}.mp3"), os.path.join(savePath,f"{n}_{yt_title}.mp3"))

        # if keepPlaylistOrder and not os.path.exists(os.path.join(savePath,f"{n}_{yt_title}{ext}")): # isVideo will always be false
        #     os.rename(os.path.join(savePath,f"{yt_title}{ext}"), os.path.join(savePath,f"{n}_{yt_title}{ext}"))

        n += 1
        print("Done")

    return True

# works
#doDownload(r"https://www.youtube.com/watch?v=-J2rSm8K9_Y", True, True, r"C:/Users/Michael_G/Downloads/New folder/", "Dominic Fike - Babydoll (Lyrics)")
#doDownload(r"https://www.youtube.com/watch?v=-J2rSm8K9_Y", True, False, r"C:/Users/Michael_G/Downloads/New folder/", "test1")
#doDownload(r"https://www.youtube.com/playlist?list=PLk-_ZH2PLUjDxolp__2NIm43WcywGme2Y", False, False, r"C:/Users/Michael_G/Downloads/New folder", keepPlaylistOrder=True)