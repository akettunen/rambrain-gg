# ram-oled-gg
unfortunately Windows is the only supported system for now :(

# Preview
This is what the program does to your OLED screen
```
RAM 52% 16.1/31
########--------
                
```

# Installation
Install requests & psutil
```
pip install requests psutil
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

Test after installation without the program in to the startup folder
```
Start-Process pythonw.exe -ArgumentList "`"C:\Users\Path\Path\sup.pyw`""
```

### COPYRIGHT (C) akettunen 2026
+ [Licence](https://github.com/akettunen/ram-oled-gg/blob/main/LICENSE)
