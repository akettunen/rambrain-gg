# ram-oled-gg
> [!IMPORTANT]
> **PROJECT IN ACTIVE DEVELOPMENT! Bugs to be expected...**
>
> If you encounter a bug, please report it here: [Issues](https://github.com/akettunen/ram-oled-gg/issues)

# Supported
+ [Windows](http://windows.com/)
+ [MacOS](https://apple.com/macos) should work with [SteelSeries GG](https://steelseries.com/gg) app...

# Preview
This is what the program does to your OLED screen
```
RAM 52% 16.1/31
########--------
                
```
<img width="720" height="540" alt="preview" src="https://github.com/user-attachments/assets/d6b567a6-7d13-46bc-b0e3-574ed9ba96a2" />

# Requirments & Installation
Requirments: [Python](https://www.python.org/), [requests](https://pypi.org/project/requests/), [psutil](https://pypi.org/project/psutil/), [Git](https://git-scm.com/install/windows)

Install [Python](https://www.python.org/) using winget:'
```
winget install Python.Python.3.13
```

Install [requests](https://pypi.org/project/requests/) & [psutil](https://pypi.org/project/psutil/) using [pip](https://pypi.org/project/pip/)
```
pip install requests psutil
```
Install [Git](https://git-scm.com/install/windows) using winget:
```
winget install --id Git.Git -e --source winget
```

Install and test
```
git clone https://github.com/akettunen/ram-oled-gg.git
cd ram-oled-gg
python3 main.py
```

Other way to test after installation
```
Start-Process pythonw.exe -ArgumentList "`"C:\Users\Path\Path\sup.pyw`""
```

Copy & paste this to your PowerShell if you want the program to open when your machine boots
```
$script  = "C:\Users\Path\Path\sup.pyw"
$pythonw = (Get-Command pythonw.exe).Source
$lnk = Join-Path ([Environment]::GetFolderPath("Startup")) "RAMOLED.lnk"
$sc = (New-Object -ComObject WScript.Shell).CreateShortcut($lnk)
$sc.TargetPath       = $pythonw
$sc.Arguments        = "`"$script`""
$sc.WorkingDirectory = Split-Path $script
$sc.Save()
```

Remove from startup folder
```
Remove-Item "$([Environment]::GetFolderPath('Startup'))\RAMOLED.lnk"
```

### COPYRIGHT (C) akettunen 2026
+ [Licence](https://github.com/akettunen/ram-oled-gg/blob/main/LICENSE)
