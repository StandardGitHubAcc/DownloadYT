The app can be run directly or be turned into an executable.

To run directly:
1. Install Python (I used version 3.13.7, but I a newer version may also work)
2. Create a virtual environment (Optional)
3. In a terminal, `pip install -r requirements.txt`
4. Run `gui.py`

To turn into an executable:
1. Do steps 1-3 above
2. `pip install pyinstaller`
3. Change directory to `DownloadYT`
4. Run the command found in `pyinstallerCMD.txt`
5. Move the executable in `dist` to wherever you want it.
6. Delete `build`, `dist`, and `YouTube Downloader.spec`

The resulting executable will only work on the operating system that it was created on (i.e. Windows 10), but the script should work no matter the platform.