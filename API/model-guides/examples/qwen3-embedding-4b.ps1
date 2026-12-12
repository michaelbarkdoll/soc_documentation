& {
    $ErrorActionPreference = 'Stop'
    $question = 'How can I reach the gateway from home?'
    $documents = @(
        'Use Git to track source code changes.'
        'Connect to the SIU VPN to use the gateway off campus.'
        'A database index speeds up a search.'
    )
    $query = "Instruct: Find passages that answer a student question.`nQuery: $question"
    $body = @{
        model = 'Qwen3-Embedding-4B'
        input = @($query) + $documents
        encoding_format = 'float'
    } | ConvertTo-Json -Depth 5
    $token = $env:SIU_AI_KEY
    if (-not $token) {
        $secret = Read-Host 'SIU AI key' -AsSecureString
        $token = [Net.NetworkCredential]::new('', $secret).Password
    }
    try {
        $reply = Invoke-RestMethod -Method Post `
            -Uri 'https://api.cs.siu.edu/v1/embeddings' `
            -Headers @{ Authorization = "Bearer $($token.Trim())" } `
            -ContentType 'application/json; charset=utf-8' -Body ([Text.Encoding]::UTF8.GetBytes($body)) `
            -TimeoutSec 120 -MaximumRedirection 0 -ErrorAction Stop
        $rows = @($reply.data | Sort-Object index)
        $q = $rows[0].embedding
        "Vectors: $($rows.Count) Dimensions: $($q.Count)"
        $matchesByScore = foreach ($row in $rows[1..($rows.Count - 1)]) {
            $v = $row.embedding
            $dot = $a = $b = 0.0
            for ($i = 0; $i -lt $q.Count; $i++) {
                $dot += $q[$i] * $v[$i]
                $a += $q[$i] * $q[$i]
                $b += $v[$i] * $v[$i]
            }
            [pscustomobject]@{
                Score = $dot / [Math]::Sqrt($a * $b)
                Passage = $documents[$row.index - 1]
            }
        }
        $matchesByScore | Sort-Object Score -Descending | ForEach-Object {
            "{0:F3}  {1}" -f $_.Score, $_.Passage
        }
    } finally {
        $token = $null
        $secret = $null
    }
}
