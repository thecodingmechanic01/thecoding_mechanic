# Registers a Windows scheduled task that renders and QAs the next reel every day.
#   powershell -ExecutionPolicy Bypass -File scripts\schedule_daily.ps1 -Time 07:00
# Remove it with:  Unregister-ScheduledTask -TaskName TheCodingMechanicDaily -Confirm:$false
param([string]$Time = "07:00")
$root = Split-Path $PSScriptRoot -Parent
$action = New-ScheduledTaskAction -Execute "$root\.venv\Scripts\python.exe" -Argument "pipeline\run_daily.py" -WorkingDirectory $root
$trigger = New-ScheduledTaskTrigger -Daily -At $Time
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Hours 1)
Register-ScheduledTask -TaskName "TheCodingMechanicDaily" -Action $action -Trigger $trigger -Settings $settings -Description "Render + QA next Coding Mechanic reel" -Force
Write-Host "Scheduled daily at $Time. Ready-to-post packages appear in output\ep<id>\READY_TO_POST.md"
