#!/usr/bin/env python3

import tkinter as tk
from tkinter import filedialog
from tkinter import ttk
from tkinter import font

import os
import sys
from pathlib import Path


import forLabel

#pytube wasn't working so using pytubefix instead, which is the same thing but kept up to date
from pytubefix import YouTube
from pytubefix import Playlist

def relPath(targetFile):
    try:
        relative = sys.MEIPASS
    except AttributeError:
        relative = Path(__file__).resolve().parent

    return os.path.join(relative, targetFile)

root = tk.Tk()
root.title("Download Youtube Videos and Playlists")
app_icon = tk.PhotoImage(file=relPath("Icon-DownloadYT.png"))
root.iconphoto(True, app_icon)

targetIsVideo = True
titleVar = tk.StringVar()
titleVar.set("")
targetType = tk.StringVar() # options: "", "Video", "Playlist"
targetType.set("")

# https://www.geeksforgeeks.org/python/pathlib-module-in-python/
DOWNLOADS_PATH = str(Path.home() / "Downloads") + os.sep       #  /  operator is overloaded in this case, so does not do division
#   os.sep is a cross-platform way to have a / or \
saveLoc = tk.StringVar()
saveLoc.set(DOWNLOADS_PATH)
saveAsVideo = tk.BooleanVar() # one variable to track whether to save as mp4 or mp3
saveAsVideo.set(1)


def lookup_url(*args):
    global targetIsVideo
    # Retrieve the current text inside the entry box
    current_text = url.get()

    try:
        titleVar.set(Playlist(current_text).title)
        targetIsVideo = False
        targetType.set("Playlist")
        saveLoc.set(os.path.dirname(saveLoc.get()))
    except Exception:
        try:
            targetIsVideo = True
            targetType.set("Video")

            saveTitle = titleVar.get()
            titleVar.set(YouTube(current_text).title)
            if saveTitle != titleVar.get(): # if the new title is different, then change the save location name, otherwise don't change filename
                
                saveExt = ".mp4"
                if not saveAsVideo.get():
                    saveExt = ".mp3"
                
                # doesn't change the folder path, just the filename at the end
                saveLoc.set(os.path.join(os.path.dirname(saveLoc.get()), titleVar.get() + saveExt))
        except Exception:
            titleVar.set("")
            targetType.set("")
            saveLoc.set(DOWNLOADS_PATH)
    
    toggle()

def highlight_url(event):
    # event.widget references the entry box that triggered the event
    event.widget.select_range(0, tk.END)
    # Move the insertion cursor to the end of the text string
    event.widget.icursor(tk.END)

frame2 = ttk.Frame(root)
url = tk.StringVar()
ttk.Label(frame2, text="URL: ").pack(side="left")
urlEntry = ttk.Entry(frame2, textvariable=url, width=50)
urlEntry.pack(side="left", fill="x", expand=True)
urlEntry.bind("<Return>", lookup_url)
#urlEntry.bind("<FocusOut>", lookup_url) # this just causes issues. Doesn't fire when clicking save location, fires when clicking download button
urlEntry.bind("<FocusIn>", highlight_url)
frame2.pack(anchor="w", fill="x")

#https://stackoverflow.com/questions/20447538/how-do-i-prepopulate-a-text-field-with-suggested-text-in-tkinter



frame5 = ttk.Frame(root)

# url.trace_add("write", on_text_change) # via AI # works, but calling the function so often makes things really slow since the video lookup is very slow
ttk.Label(frame5, text="Title: ").grid(row=0, column=0)
ttk.Label(frame5, textvariable=titleVar).grid(row=0, column=1)
ttk.Label(frame5, text="Type: ").grid(row=1, column=0)
ttk.Label(frame5, textvariable=targetType).grid(row=1, column=1, sticky="w")
frame5.pack(anchor="w")

frame4 = ttk.Frame(root)
ttk.Label(frame4, text="Save to: ").pack(side="left")


#https://www.geeksforgeeks.org/python/underline-text-in-tkinter-label-widget/
underlined_font = font.Font(family="Arial", size=9, underline=True)
normal_font = font.Font(family="Arial", size=9, underline=False)

#https://stackoverflow.com/questions/62010526/mouse-over-event-in-tkinter
#https://stackoverflow.com/questions/24751423/flexible-in-line-variable-assignment
saveLocLabel = tk.Label(frame4, font=normal_font, cursor="hand2", textvariable=saveLoc)
saveLocLabel.pack(side="left")

# event=True is needed because using .bind() sends an argument to the function while command= does not (?)
# the =True was just done to make the argument optional, so that both .bind() and command= would work
# I am not longer using command= because there is no longer a button widget that uses this
def browse(event=True):
    global saveLoc
    filename = ""
    if targetIsVideo: # is video
        if len(titleVar.get()) > 0:
            # asksaveasfile creates the file when I press "save", asksaveasfilename does not
            filename = filedialog.asksaveasfilename(
                                title="Save As...",
                                initialdir=DOWNLOADS_PATH,
                                initialfile=titleVar.get(),
                                defaultextension=".mp4", # with this, the extension is automatically switched when filetypes is switched
                                filetypes=(("Video", "*.mp4"),("Audio", "*.mp3"),)
                                )

            if len(filename) > 0:
                if filename.endswith(".mp3"):
                    saveAsVideo.set(0)
                else:
                    saveAsVideo.set(1)

    else: # is playlist
        filename = filedialog.askdirectory(initialdir=DOWNLOADS_PATH, title="Save To Folder...")

    if filename != "":
        saveLoc.set(filename)


#browseButton = ttk.Button(frame4, command=lambda: browse(), width=14, text="Browse").pack(side="left")

# These functions are only here because can't do assignment in lambda
def _saveLocLabel_underline(event):
    saveLocLabel["font"] = underlined_font
def _saveLocLabel_normal(event):
    saveLocLabel["font"] = normal_font
saveLocLabel.bind("<Enter>", _saveLocLabel_underline)
saveLocLabel.bind("<Leave>", _saveLocLabel_normal)
saveLocLabel.bind("<Button-1>", browse)

frame4.pack(anchor="w")


frame3 = ttk.Frame(root)
line1 = ttk.Frame(frame3)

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
    if targetIsVideo:
        frame3.pack_forget()
    else:
        frame3.pack(anchor="w", after=frame4)




downloadBtn = ttk.Button(root, text="Download")
downloadBtn.pack(side="left")

from downloadYT_logic2 import doDownload
def download():
    if len(targetType.get()) == 0 or len(url.get()) == 0:
        return

    downloadBtn.config(state="disabled")
    downloadBtn.update_idletasks() # force gui to update right away

    saveTo = saveLoc.get()
    if targetIsVideo:
        saveTo = os.path.dirname(saveLoc.get())
    
    # print(saveLoc.get())
    # print(os.path.basename(saveLoc.get()))
    # print(Path(saveLoc.get()).stem, Path(saveLoc.get()).name)
    # print(os.path.dirname(os.path.abspath(saveLoc.get()))) # doesn't work properly
    # print(os.path.dirname(saveLoc.get()))
    # print(saveTo)
    # print("##################")
    # neither os.path.dirname(saveLoc.get())
    #   nor os.path.dirname(os.path.abspath(saveLoc.get())))
    #   work for both cases of playlist and single video
    
    doDownload(inputUrl=url.get(),
                                isVideo=targetIsVideo,
                                saveAsMP4=saveAsVideo.get(),
                                savePath=saveTo, 
                                title=str(Path(saveLoc.get()).stem), # is not used if input is a playlist, so doesn't matter that it is nonsense in that situation
                                keepPlaylistOrder=playlistOrderCheck.get()
                                )
    
    downloadBtn.config(state="normal")
    downloadBtn.update_idletasks() # force gui to update right away

downloadBtn.config(command=download)

root.mainloop()

