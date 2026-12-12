& {
    $ErrorActionPreference = 'Stop'
    $path = (Resolve-Path -LiteralPath '.\dialog.png' -ErrorAction Stop).Path
    $bytes = [IO.File]::ReadAllBytes($path)
    if ($bytes.Length -lt 8 -or [BitConverter]::ToString($bytes, 0, 8) -ne '89-50-4E-47-0D-0A-1A-0A') {
        throw 'Choose a valid PNG file.'
    }
    $image = [Convert]::ToBase64String($bytes)
    $body = @{
        model = 'Holo4-27B'
        messages = @(@{
            role = 'user'
            content = @(
                @{
                    type = 'image_url'
                    image_url = @{ url = "data:image/png;base64,$image" }
                }
                @{
                    type = 'text'
                    text = 'Read the two button labels from left to right. Return just the labels separated by a comma. Do not take any action.'
                }
            )
        })
        max_tokens = 512
    } | ConvertTo-Json -Depth 8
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
