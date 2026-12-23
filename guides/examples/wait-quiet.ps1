# Waits until the PC has been quiet for 5 minutes in a row, then exits 0. Starts nothing.
# Quiet sample: CPU load under $MaxLoad percent AND none of the project's own long runs alive (put their names in the -match line below).
# A busy sample resets the count. Gives up (exit 2) after $MaxHours.
param([int]$MaxLoad = 15, [int]$QuietSeconds = 300, [int]$Every = 10, [double]$MaxHours = 10)
$log = Join-Path $env:TEMP 'wait-quiet.log'
$need = [math]::Ceiling($QuietSeconds / $Every)
$quiet = 0
$stopAt = (Get-Date).AddHours($MaxHours)
"$(Get-Date -Format s) armed: load under $MaxLoad% and no project run, for $QuietSeconds s" | Out-File $log -Encoding utf8
while ((Get-Date) -lt $stopAt) {
    $load = (Get-CimInstance Win32_Processor | Measure-Object -Property LoadPercentage -Average).Average
    $runs = @(Get-CimInstance Win32_Process -Filter "Name like 'python%' or Name like 'py.exe'" |
        Where-Object { $_.CommandLine -match 'your_long_tool\.py|your_other_tool\.py|overnight\.py|regress\.py|bench\.py|multiprocessing-fork' }).Count
    if ($load -lt $MaxLoad -and $runs -eq 0) { $quiet++ } else {
        if ($quiet -gt 0) { "$(Get-Date -Format s) reset after $($quiet * $Every) s quiet: load $load%, project processes $runs" | Out-File $log -Append -Encoding utf8 }
        $quiet = 0
    }
    if ($quiet -ge $need) {
        $other = @(Get-Process -Name YourProgram -ErrorAction SilentlyContinue).Count
        $msg = "$(Get-Date -Format s) QUIET for $QuietSeconds s (last load $load%). YourProgram running: $other. Start the trial cycle: <path to the file that says how to start>"
        $msg | Out-File $log -Append -Encoding utf8
        $msg
        exit 0
    }
    Start-Sleep -Seconds $Every
}
"$(Get-Date -Format s) gave up after $MaxHours h without 5 quiet minutes" | Tee-Object -FilePath $log -Append
exit 2
