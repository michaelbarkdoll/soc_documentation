& {
    $ErrorActionPreference = 'Stop'
    $body = @{
        model = 'D3-Nano'
        input = 'I am off campus. How do I connect to the SIU VPN?'
        questions = @(
            @{
                name = 'vpn_help'
                type = 'predicate'
                instructions = 'Is the sender asking for help connecting to a VPN?'
            }
            @{
                name = 'topic'
                type = 'choice'
                instructions = 'Which topic best matches this request?'
                choices = @(
                    @{ value = 'printing' }
                    @{ value = 'network' }
                    @{ value = 'library' }
                )
            }
        )
    } | ConvertTo-Json -Depth 6
    $token = $env:SIU_AI_KEY
    if (-not $token) {
        $secret = Read-Host 'SIU AI key' -AsSecureString
        $token = [Net.NetworkCredential]::new('', $secret).Password
    }
    try {
        $reply = Invoke-RestMethod -Method Post `
            -Uri 'https://api.cs.siu.edu/v1/decisions' `
            -Headers @{ Authorization = "Bearer $($token.Trim())" } `
            -ContentType 'application/json; charset=utf-8' -Body ([Text.Encoding]::UTF8.GetBytes($body)) `
            -TimeoutSec 120 -MaximumRedirection 0 -ErrorAction Stop
        $topic = $reply.answers | Where-Object { $_.name -eq 'topic' }
        $vpn = $reply.answers | Where-Object { $_.name -eq 'vpn_help' }
        "Topic: $($topic.choice)"
        "VPN question: {0:F3}" -f $vpn.probability
    } finally {
        $token = $null
        $secret = $null
    }
}
