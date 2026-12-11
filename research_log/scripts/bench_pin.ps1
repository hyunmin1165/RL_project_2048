# Compare CPU affinity and process priority with six training threads.
$ErrorActionPreference = "Stop"
$scripts = $PSScriptRoot
$py = Join-Path $scripts '..\..\rl2048\.venv\Scripts\python.exe'
$O = "..\..\rl2048\outputs\exp"
$common = "nt6.py train --init $O\R300\weights_final.npy --init-tc $O\R300 --games 100000000 --minutes 1.5 --alpha 0.0025 --tc --mode backward --seed 5 --log-every 500 --eval-games 0 --no-save-weights --threads 6"
$runs = @(
    @{ id = "T908"; mask = 0; prio = "Normal" },
    @{ id = "T912"; mask = 0x555; prio = "Normal" },
    @{ id = "T913"; mask = 0x555; prio = "Normal" },
    @{ id = "T914"; mask = 0x555; prio = "High" }
)
foreach ($r in $runs) {
    $log = "$scripts\$O\logs\$($r.id).log"
    $p = Start-Process -FilePath $py -ArgumentList "$common --id $($r.id)" -WorkingDirectory $scripts `
        -NoNewWindow -PassThru -RedirectStandardOutput $log -RedirectStandardError "$log.err"
    if ($r.mask -ne 0) { $p.ProcessorAffinity = [IntPtr]$r.mask }
    $p.PriorityClass = $r.prio
    $p.WaitForExit()
    "$($r.id) mask=$('0x{0:X}' -f $r.mask) prio=$($r.prio) exit=$($p.ExitCode)"
}
