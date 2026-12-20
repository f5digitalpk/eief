param([Parameter(Mandatory=$true)][string]$Root,[Parameter(Mandatory=$true)][string]$State)
$ErrorActionPreference = "Stop"
Set-Location -LiteralPath $Root
python "skills/eief-automation-engine/automation.py" --state $State daemon --interval 15
exit $LASTEXITCODE
