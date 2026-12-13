$ErrorActionPreference = "Stop"

$desktopDir = [Environment]::GetFolderPath("Desktop")
if ([string]::IsNullOrWhiteSpace($desktopDir) -or -not (Test-Path -LiteralPath $desktopDir)) {
    if (Test-Path -LiteralPath "C:\Users\16569\OneDrive\Desktop") {
        $desktopDir = "C:\Users\16569\OneDrive\Desktop"
    } elseif (Test-Path -LiteralPath "C:\Users\16569\Desktop") {
        $desktopDir = "C:\Users\16569\Desktop"
    } else {
        throw "Could not resolve Desktop directory."
    }
}

$projectDir = "C:\Users\16569\.gemini\antigravity\scratch\english-mastery-os"
$launcherScript = Join-Path $projectDir "launch_app.pyw"
$iconPath = Join-Path $projectDir "assets\app_icon.ico"
$pythonwPath = "D:\python\pythonw.exe"
if (-not (Test-Path -LiteralPath $pythonwPath)) {
    $cmd = Get-Command pythonw.exe -ErrorAction SilentlyContinue
    if ($cmd) { $pythonwPath = $cmd.Source }
}

$shortcutPath = Join-Path $desktopDir "English Mastery OS.lnk"

$wsh = New-Object -ComObject WScript.Shell
$sc = $wsh.CreateShortcut($shortcutPath)
$sc.TargetPath = $pythonwPath
$sc.Arguments = "`"$launcherScript`""
$sc.WorkingDirectory = $projectDir
$sc.IconLocation = "$iconPath,0"
$sc.Description = "English Mastery OS - Native Vocab, 1984 Companion, SSCI Phrasebank & 90s Feynman Speaking"
$sc.WindowStyle = 1
$sc.Save()

Write-Output "SHORTCUT_CREATED=$shortcutPath"
