param(
    [Parameter(Mandatory = $true)]
    [string]$RepoUrl
)

$ErrorActionPreference = "Stop"
Set-Location -LiteralPath $PSScriptRoot

$existing = git remote
if ($existing -contains "origin") {
    git remote set-url origin $RepoUrl
} else {
    git remote add origin $RepoUrl
}

git add -A
$status = git status --porcelain
if ($status) {
    git commit -m "chore: update English Mastery OS PWA"
}

git branch -M main
git push -u origin main

Write-Output ""
Write-Output "✅ 已推送到 GitHub！接下来只需一步开启手机网址："
Write-Output "打开你的仓库页面 -> Settings -> Pages -> Source 选 'Deploy from a branch' -> Branch 选 'main' / '/ (root)' -> Save。"
Write-Output "等待约 60 秒后，即可在 iPhone Safari 打开 https://<你的用户名>.github.io/<仓库名>/ 并『添加到主屏幕』！"
