# Desktop Chat AutoSender (Python)

This small tool types messages into any desktop chat app using global hotkeys.

Files
- `autosender.py` — main script (GUI + hotkeys)
- `requirements.txt` — pip install list

Quick install (PowerShell)

```powershell
pip install -r requirements.txt
```

Or install packages individually:

```powershell
pip install pyautogui keyboard pygetwindow
```

Notes
- On Windows, the `keyboard` package may require running your terminal/IDE as Administrator for global hotkeys to work while other apps are focused.
- `pyautogui.FAILSAFE` is enabled: move the mouse to the top-left corner to abort automated typing immediately.
- Test first using Notepad: open Notepad, focus it, use the `Test Type` button or start the bot with a small sample list.
- If hotkeys don't trigger, try running PowerShell (or your editor) as Administrator.

Usage
1. Edit `autosender.py` and enter the target window title (leave blank to allow any active window).
2. Add one message per line in the message list.
3. Adjust "Delay between messages" and "Per-character typing delay".
4. Optionally enable "Single pass" to send the list once and stop.
5. Press `F8` to Start and `F9` to Stop (or click the buttons in the GUI).

Safety
- Always test in a safe environment (Notepad) before using with real chats.
- Set sensible delays to avoid rate-limiting or accidental spamming.

Location
- Script saved at: `e:\Work\Python\ChatBot\autosender.py`

If you want, I can also commit these files to a git repo or add a basic launcher script. What would you like next?