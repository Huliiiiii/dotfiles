# yazi
function y {
    $tmp = [System.IO.Path]::GetTempFileName()
    yazi $args --cwd-file "$tmp"
    $cwd = Get-Content -Path $tmp
    if (-not [String]::IsNullOrEmpty($cwd) -and $cwd -ne $PWD.Path) {
        Set-Location -LiteralPath $cwd
    }
    Remove-Item -Path $tmp
}

function mklink {
    param(
        [Parameter(Mandatory = $true)]
        [string]$From,

        [Parameter(Mandatory = $true)]
        [string]$To
    )

    New-Item -ItemType SymbolicLink -Path $To -Target $From
}

function proxy {
    $env:HTTP_PROXY = 'http://127.0.0.1:7890'
    $env:HTTPS_PROXY = 'http://127.0.0.1:7890'
    $env:ALL_PROXY = 'http://127.0.0.1:7890'
}

function unproxy {
    Remove-Item Env:HTTP_PROXY, Env:HTTPS_PROXY, Env:ALL_PROXY -ErrorAction SilentlyContinue
}

function hashb3 {
    [CmdletBinding()]
    param(
        [Parameter(
            Mandatory,
            Position = 0,
            ValueFromPipeline,
            ValueFromRemainingArguments
        )]
        [string[]]$Path
    )

    process {
        foreach ($item in $Path) {
            $file = Get-Item -LiteralPath $item

            if ($file.PSIsContainer) {
                Write-Error "Skipping directory: $($file.FullName)"
                continue
            }

            $hash = (b3sum $file.FullName).Split(" ")[0].ToLower()
            $newName = "$hash$($file.Extension)"
            $target = Join-Path $file.DirectoryName $newName

            if (Test-Path -LiteralPath $target) {
                Write-Error "Already exists: $target"
                continue
            }

            Rename-Item -LiteralPath $file.FullName -NewName $newName
            Write-Host "$($file.Name) -> $newName"
        }
    }
}

function wezssh() {
    param(
        [Parameter(Position = 0)]
        [string]$target
    )

    Start-Process wezterm -WindowStyle Hidden -ArgumentList "ssh $target"
}

function dl {
    param (
        [string]$url,
        [string[]]$ExtraArgs
    )

    if ([string]::IsNullOrWhiteSpace($url)) {
        Write-Error 'Error: URL cannot be empty.'
        return
    }

    do {
        Write-Host "Trying to download $url..."
        wget -c -t 0 --retry-connrefused --waitretry=5 @ExtraArgs $url
        $success = $LASTEXITCODE
        if ($success -ne 0) {
            Write-Host 'Download failed. Retrying in 5 seconds...'
            Start-Sleep -Seconds 5
        }
    } while ($success -ne 0)

    Write-Host 'Download completed successfully!'
}

function Restart-Gpu {
    param(
        [string]$FriendlyName = 'NVIDIA GeForce RTX 2060'
    )

    Get-PnpDevice -FriendlyName $FriendlyName | Disable-PnpDevice -Confirm:$false -ErrorAction Stop
    Start-Sleep -Seconds 5
    Get-PnpDevice -FriendlyName $FriendlyName | Enable-PnpDevice -Confirm:$false -ErrorAction Stop
}

function Measure-SshLatency {
    <#
    .SYNOPSIS
    Measures round-trip latency over one established SSH session.
    .DESCRIPTION
    Runs cat on the destination and times each line sent to it until the
    same line comes back. The initial connection and warm-up are excluded.
    The destination must have a trusted host key, support non-interactive
    authentication, and provide cat.
    ConnectTimeout limits SSH connection setup and each wait for an echo.
    #>
    [CmdletBinding()]
    param(
        [Parameter(Mandatory, Position = 0)]
        [ValidateNotNullOrWhiteSpace()]
        [string]$Destination,

        [ValidateRange(1, 65535)]
        [int]$Port,

        [ValidateRange('Positive')]
        [int]$Count = 5,

        [ValidateRange('Positive')]
        [int]$ConnectTimeout = 5
    )

    $ssh = Get-Command ssh -CommandType Application -ErrorAction Stop | Select-Object -First 1
    $sshArguments = @(
        '-T', '-S', 'none'
        '-o', 'BatchMode=yes'
        '-o', 'StrictHostKeyChecking=yes'
        '-o', 'UpdateHostKeys=no'
        '-o', 'ClearAllForwardings=yes'
        '-o', 'StdinNull=no'
        '-o', 'ConnectionAttempts=1'
        '-o', "ConnectTimeout=$ConnectTimeout"
    )
    if ($PSBoundParameters.ContainsKey('Port')) {
        $sshArguments += '-p', $Port
    }
    $sshArguments += '--', $Destination, 'cat'

    $startInfo = [Diagnostics.ProcessStartInfo]::new($ssh.Source)
    $startInfo.UseShellExecute = $false
    $startInfo.RedirectStandardInput = $true
    $startInfo.RedirectStandardOutput = $true
    $startInfo.RedirectStandardError = $true
    $startInfo.StandardInputEncoding = [Text.Encoding]::ASCII
    $startInfo.CreateNoWindow = $true
    foreach ($argument in $sshArguments) {
        $startInfo.ArgumentList.Add($argument)
    }

    $timeout = [TimeSpan]::FromSeconds($ConnectTimeout)
    $prefix = [guid]::NewGuid().ToString('N')
    $samples = [Collections.Generic.List[double]]::new()
    $attempts = 0
    $failure = $null
    $sshDetail = $null
    $sshProcess = [Diagnostics.Process]::Start($startInfo)
    try {
        $sshInput = $sshProcess.StandardInput
        $sshInput.NewLine = "`n"
        $sshOutput = $sshProcess.StandardOutput
        $sshError = $sshProcess.StandardError.ReadToEndAsync()

        for ($probe = 0; $probe -le $Count; $probe++) {
            $attempts = $probe
            $line = "$prefix-$probe"
            $timer = [Diagnostics.Stopwatch]::StartNew()
            $sshInput.WriteLine($line)
            $sshInput.Flush()

            do {
                $remaining = $timeout - $timer.Elapsed
                if ($remaining -le [TimeSpan]::Zero) {
                    throw [TimeoutException]::new()
                }
                $echo = $sshOutput.ReadLineAsync().WaitAsync($remaining).GetAwaiter().GetResult()
                if ($null -eq $echo) {
                    throw [IO.EndOfStreamException]::new('SSH closed before returning an echo.')
                }
            } until ($echo -ceq $line)
            $timer.Stop()

            if ($probe -gt 0) {
                $elapsedMs = $timer.Elapsed.TotalMilliseconds
                $samples.Add($elapsedMs)
                Write-Host ('{0}/{1}  {2:F2} ms' -f $probe, $Count, $elapsedMs)
            }
        }
    } catch [TimeoutException] {
        $failure = "No SSH echo within $ConnectTimeout s."
    } catch [IO.IOException] {
        $failure = $_.Exception.Message
    } finally {
        try {
            if (-not $sshProcess.HasExited) {
                try {
                    $sshInput.Close()
                } catch [IO.IOException] {
                    # The SSH process may already have closed its input.
                }
                if (-not $sshProcess.WaitForExit(500)) {
                    try {
                        $sshProcess.Kill($true)
                    } catch [InvalidOperationException] {
                        if (-not $sshProcess.HasExited) { throw }
                    }
                    $null = $sshProcess.WaitForExit(500)
                }
            }
            if ($failure -and $sshError.IsCompletedSuccessfully) {
                $sshDetail = $sshError.Result.Trim()
            }
        } finally {
            $sshProcess.Dispose()
        }
    }

    if ($failure) {
        $phase = if ($attempts -eq 0) { 'warm-up' } else { "$attempts/$Count" }
        Write-Warning ("$Destination ($phase): $failure $sshDetail".Trim())
    }

    $stats = $samples | Measure-Object -Minimum -Average -Maximum
    [pscustomobject]@{
        Destination = $Destination
        Attempts    = $attempts
        Succeeded   = $stats.Count
        Failed      = $attempts - $stats.Count
        MinMs       = if ($stats.Count) { [math]::Round($stats.Minimum, 2) }
        AvgMs       = if ($stats.Count) { [math]::Round($stats.Average, 2) }
        MaxMs       = if ($stats.Count) { [math]::Round($stats.Maximum, 2) }
    }
}
