
import tkinter as tk
from tkinter import filedialog
from tkinter import ttk

import os
from pathlib import Path

root = tk.Tk()


frame1 = ttk.Frame(root)
targetIsVideo = tk.BooleanVar()
targetIsVideo.set(1) # if false, then target is playlist
ttk.Label(frame1, text="Download: ").grid(column=0, row=0)
ttk.Radiobutton(frame1, text="Video", value=1, variable=targetIsVideo).grid(column=1, row=0)
ttk.Radiobutton(frame1, text="Playlist", value=0, variable=targetIsVideo).grid(column=2, row=0)
frame1.pack(anchor="w")

frame2 = ttk.Frame(root)
url = tk.StringVar()
ttk.Label(frame2, text="URL: ").pack(side="left")
ttk.Entry(frame2, textvariable=url, width=50).pack(side="left", fill="x", expand=True)
frame2.pack(anchor="w", fill="x")

frame3 = ttk.Frame(root)
saveAsVideo = tk.BooleanVar()
saveAsVideo.set(1)
ttk.Label(frame3, text="Save as: ").pack(side="left")
ttk.Radiobutton(frame3, text="Video (mp4)", value=1, variable=saveAsVideo).pack(side="left")
ttk.Radiobutton(frame3, text="Audio (mp3)", value=0, variable=saveAsVideo).pack(side="left")
frame3.pack(anchor="w")

frame4 = ttk.Frame(root)
ttk.Label(frame4, text="Save to: ").pack(side="left")
# https://www.geeksforgeeks.org/python/pathlib-module-in-python/
DOWNLOADS_PATH = Path.home() / "Downloads" #  /  operator is overloaded in this case, so does not do division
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
frame4.pack(anchor="w")



root.mainloop()

