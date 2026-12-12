# rambrain-gg
> [!IMPORTANT]
> **PROJECT IN DEVELOPMENT! Bugs to be expected...**
>
> If you encounter a bug, please report it here: [Issues](https://github.com/akettunen/rambrain-gg/issues)

# Supported
+ [Windows](http://windows.com/)
  + ### Keyboards
    If you happen to own an untested keyboard, could you please let me know?
    + [Apex 5](https://steelseries.com/gaming-keyboards/apex-5)
    + [Apex 7 / 7 TKL](https://steelseries.com/gaming-keyboards/apex-7?keyboardSize=tkl&switchType=red-qx2-mechanical&keyboardLanguage=english&color=black)
    + [Apex Pro 2023 / Pro TKL 2023](https://steelseries.com/gaming-keyboards/apex-pro-2023) **(Tested)**

# Preview
This is what the program does to your OLED screen
```
RAM 52% 16.1/31
########--------
                
```
<img width="720" height="540" alt="preview" src="https://github.com/akettunen/rambrain-gg/blob/main/preview.png?raw=true" />

# Requirements, Installation, Updating
Requirements: [Python](https://www.python.org/), [requests](https://pypi.org/project/requests/), [psutil](https://pypi.org/project/psutil/), [Git](https://git-scm.com/install/windows)

Install [Python](https://www.python.org/) using winget:
```
winget install Python.Python.3.13
```

Install [requests](https://pypi.org/project/requests/) & [psutil](https://pypi.org/project/psutil/) using [pip](https://pypi.org/project/pip/):
```
pip install requests psutil
```
Install [Git](https://git-scm.com/install/windows) using winget:
```
winget install --id Git.Git -e --source winget
```

Install and test:
```
git clone https://github.com/akettunen/rambrain-gg.git
cd rambrain-gg
.\main.py
```

Update program:
```
cd rambrain-gg
git pull
```

Other way to test after installation
```
Start-Process pythonw.exe -ArgumentList "`"C:\Users\Path\Path\sup.pyw`""
```

Copy & paste this to your PowerShell if you want the program to open when your machine boots
```
$script  = "C:\Users\Path\Path\sup.pyw"
$pythonw = (Get-Command pythonw.exe).Source
$lnk = Join-Path ([Environment]::GetFolderPath("Startup")) "RAMBRAIN.lnk"
$sc = (New-Object -ComObject WScript.Shell).CreateShortcut($lnk)
$sc.TargetPath       = $pythonw
$sc.Arguments        = "`"$script`""
$sc.WorkingDirectory = Split-Path $script
$sc.Save()
```

Remove from startup folder
```
Remove-Item "$([Environment]::GetFolderPath('Startup'))\RAMBRAIN.lnk"
```

### COPYRIGHT (C) akettunen 2026
+ [Licence](https://github.com/akettunen/rambrain-gg/blob/main/LICENSE)
