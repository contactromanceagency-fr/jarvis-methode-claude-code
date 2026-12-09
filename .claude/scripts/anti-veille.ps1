# Equivalent Windows de "caffeinate -i" : empeche la mise en veille tant que ce script tourne.
# Usage : powershell -NoProfile -ExecutionPolicy Bypass -File anti-veille.ps1 -Secondes 10800
param([int]$Secondes = 10800)

Add-Type -Namespace Jarvis -Name Power -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint esFlags);'

# 2147483649 = ES_CONTINUOUS | ES_SYSTEM_REQUIRED : bloque la veille par inactivite, l'ecran peut s'eteindre
# 2147483648 = ES_CONTINUOUS seul : rend la main a Windows
[Jarvis.Power]::SetThreadExecutionState([uint32]2147483649) | Out-Null
try {
    Start-Sleep -Seconds $Secondes
}
finally {
    [Jarvis.Power]::SetThreadExecutionState([uint32]2147483648) | Out-Null
}
