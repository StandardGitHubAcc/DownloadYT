
import tkinter as tk
from tkinter import filedialog
from tkinter import ttk

import os
from pathlib import Path


import forLabel

#pytube wasn't working so using pytubefix instead, which is the same thing but kept up to date
from pytubefix import YouTube #from pytube import YouTube
from pytubefix import Playlist



root = tk.Tk()


frame1 = ttk.Frame(root)
targetIsVideo = tk.BooleanVar()
targetIsVideo.set(1) # if false, then target is playlist
ttk.Label(frame1, text="Download: ").grid(column=0, row=0)
ttk.Radiobutton(frame1, text="Video", value=1, variable=targetIsVideo, command=lambda: toggle()).grid(column=1, row=0)
ttk.Radiobutton(frame1, text="Playlist", value=0, variable=targetIsVideo, command=lambda: toggle()).grid(column=2, row=0, padx=[5, 0])
frame1.pack(anchor="w")

frame2 = ttk.Frame(root)
url = tk.StringVar()
ttk.Label(frame2, text="URL: ").pack(side="left")
ttk.Entry(frame2, textvariable=url, width=50).pack(side="left", fill="x", expand=True)
frame2.pack(anchor="w", fill="x")


# via AI
def on_text_change(*args):
    # Retrieve the current text inside the entry box
    current_text = url.get()
    print(current_text)

    try:
        print(Playlist(current_text).title)
        print("playlist")
        titleVar.set(Playlist(current_text).title)
    except Exception:
        try:
            print(YouTube(current_text).title)
            print("video")
            titleVar.set(YouTube(current_text).title)
        except Exception:
            pass
    
    


frame5 = ttk.Frame(root)
titleVar = tk.StringVar()
titleVar.set("")
url.trace_add("write", on_text_change) # via AI
ttk.Label(frame5, text="Title: ").pack(side="left")
ttk.Label(frame5, textvariable=titleVar).pack(side="left")
frame5.pack(anchor="w")

frame4 = ttk.Frame(root)
ttk.Label(frame4, text="Save to: ").pack(side="left")
# https://www.geeksforgeeks.org/python/pathlib-module-in-python/
DOWNLOADS_PATH = Path.home() / "Downloads" #  /  operator is overloaded in this case, so does not do division

'''
saveLoc = DOWNLOADS_PATH
saveName = ""

def browse():
    global saveLoc
    filename = ""

    if targetIsVideo.get():

        tmpSaveName = ""
        saveType = ""

        if saveName == "":
            if url.get().__len__() > 0:
                tmpSaveName = url.get()
            else:
                if saveAsVideo.get():
                    tmpSaveName = "video"
                else:
                    tmpSaveName = "audio"

            if saveAsVideo.get():
                saveType = (("Video", "*.mp4"),) # for some reason must have the  ,  after the pair or else filedialog breaks
                tmpSaveName += ".mp4"
            else:
                saveType = (("Audio", "*.mp3"), )
                tmpSaveName += ".mp3"
        
        else:
            tmpSaveName = saveName

        
        
        filename = filedialog.asksaveasfile(
                                title="Save As...",
                                initialdir=DOWNLOADS_PATH,
                                initialfile=tmpSaveName,
                                filetypes=saveType
                                )
        
    else:

        filename = filedialog.askdirectory(initialdir=DOWNLOADS_PATH, title="Save To Folder...")

    if filename != "":
        saveLoc = filename

browseButton = ttk.Button(frame4, command=lambda: browse(), width=14, text="Browse").pack(side="left")
'''

saveLoc = tk.StringVar()
saveLoc.set("")

def browse():
    if targetIsVideo.get():
        initialName = ""
        if url.get().__len__() > 0:
            pass
        else:
            pass

    else:
        filename = filedialog.askdirectory(initialdir=DOWNLOADS_PATH, title="Save To Folder...")

    print(filename)
    if filename != "":
        saveLoc.set(filename)

browseButton = ttk.Button(frame4, command=lambda: browse(), width=14, text="Browse").pack(side="left")

frame4.pack(anchor="w")


frame3 = ttk.Frame(root)
line1 = ttk.Frame(frame3)
saveAsVideo = tk.BooleanVar()
saveAsVideo.set(1)
ttk.Label(line1, text="Save as: ").pack(side="left")
ttk.Radiobutton(line1, text="Video (mp4)", value=1, variable=saveAsVideo).pack(side="left")
ttk.Radiobutton(line1, text="Audio (mp3)", value=0, variable=saveAsVideo).pack(side="left", padx=[5, 0])
line1.grid(row=0, column=0)

line2 = tk.Frame(frame3)
playlistOrderCheck = tk.BooleanVar()
playlistOrderCheck.set(0)
playlistOrderCheckbtn = ttk.Checkbutton(line2, variable=playlistOrderCheck)
forLabel.checkLabel(line2, text="Keep playlist order? ", _for=playlistOrderCheckbtn).grid(row=0, column=0, sticky="w")
playlistOrderCheckbtn.grid(row=0, column=1, sticky="w")
line2.grid(row=1, column=0, sticky="we")
#frame3.pack(anchor="w", after=frame2)

def toggle():
    if targetIsVideo.get():
        frame3.pack_forget()
    else:
        frame3.pack(anchor="w", after=frame4)





def download():
    if url.get().__len__() == 0:
        return

ttk.Button(root, text="Download", command=download).pack(side="left")

root.mainloop()

