& {
    $ErrorActionPreference = 'Stop'
    $question = 'How can I reach the gateway from home?'
    $documents = @(
        'Use Git to track source code changes.'
        'Connect to the SIU VPN to use the gateway off campus.'
        'A database index speeds up a search.'
    )
    $body = @{
        model = 'Qwen3-Reranker-4B'
        query = $question
        documents = $documents
        top_n = 2
    } | ConvertTo-Json -Depth 5
    $token = $env:SIU_AI_KEY
    if (-not $token) {
        $secret = Read-Host 'SIU AI key' -AsSecureString
        $token = [Net.NetworkCredential]::new('', $secret).Password
    }
    try {
        $reply = Invoke-RestMethod -Method Post `
            -Uri 'https://api.cs.siu.edu/v1/rerank' `
            -Headers @{ Authorization = "Bearer $($token.Trim())" } `
            -ContentType 'application/json; charset=utf-8' -Body ([Text.Encoding]::UTF8.GetBytes($body)) `
            -TimeoutSec 120 -MaximumRedirection 0 -ErrorAction Stop
        foreach ($match in $reply.results) {
            $i = $match.index
            "Document {0}: {1:F6}  {2}" -f $i, $match.relevance_score, $documents[$i]
        }
    } finally {
        $token = $null
        $secret = $null
    }
}
