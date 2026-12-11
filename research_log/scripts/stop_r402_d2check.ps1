# Stop the depth-2 comparison jobs. Existing result JSONs can be reused.
$exp = Join-Path $PSScriptRoot '..\..\rl2048\outputs\exp'
New-Item -ItemType File -Force -Path "$exp\plan_queue\STOP_R402d2" | Out-Null
$all = Get-CimInstance Win32_Process
$runner = $all | Where-Object { $_.Name -eq 'bash.exe' -and $_.CommandLine -match 'run_r402_d2check' }
$py = $all | Where-Object { $_.Name -eq 'python.exe' -and $_.CommandLine -match 'R402d2' }
foreach ($p in $runner) { try { Stop-Process -Id $p.ProcessId -Force -ErrorAction Stop } catch {} }
foreach ($p in $py) { taskkill /T /F /PID $p.ProcessId 2>$null | Out-Null }
Start-Sleep -Seconds 2
$left = Get-CimInstance Win32_Process | Where-Object { ($_.Name -eq 'bash.exe' -and $_.CommandLine -match 'run_r402_d2check') -or ($_.Name -eq 'python.exe' -and $_.CommandLine -match 'R402d2') }
$msg = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') STOPPED by stop_r402_d2check.ps1 (runner $($runner.Count), python $($py.Count) killed; left $($left.Count))"
Add-Content -Path "$exp\plan_queue\R402d2_status.log" -Value $msg -Encoding utf8
$msg
