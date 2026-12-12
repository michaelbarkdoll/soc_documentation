& {
    $ErrorActionPreference = 'Stop'
    $prompt = (
        "What does list(range(2, 9, 3)) return in Python? Give the " +
        "list first, then explain the stopping rule in one " +
        "sentence."
    )
    $body = @{
        model = 'Qwen3.8-27B'
        messages = @(@{ role = 'user'; content = $prompt })
        max_tokens = 1024
    } | ConvertTo-Json -Depth 6
    $token = $env:SIU_AI_KEY
    if (-not $token) {
        $secret = Read-Host 'SIU AI key' -AsSecureString
        $token = [Net.NetworkCredential]::new('', $secret).Password
    }
    try {
        $response = Invoke-WebRequest -UseBasicParsing -Method Post `
            -Uri 'https://api.cs.siu.edu/v1/chat/completions' `
            -Headers @{ Authorization = "Bearer $($token.Trim())" } `
            -ContentType 'application/json; charset=utf-8' -Body ([Text.Encoding]::UTF8.GetBytes($body)) `
            -TimeoutSec 120 -MaximumRedirection 0 -ErrorAction Stop
        $stream = $response.RawContentStream
        $stream.Position = 0
        $reader = [IO.StreamReader]::new($stream, [Text.Encoding]::UTF8)
        try {
            $reply = $reader.ReadToEnd() | ConvertFrom-Json
        } finally {
            $reader.Dispose()
        }
        ([string]$reply.choices[0].message.content).Trim()
        if ($reply.choices[0].finish_reason -eq "length") {
            Write-Warning "The reply hit the token limit."
        }
    } finally {
        $token = $null
        $secret = $null
    }
}
