$ErrorActionPreference = 'Stop'
$rawRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../big-raw-files'))
$clipShell = New-Object -ComObject Shell.Application
$rawFiles = @(Get-ChildItem -LiteralPath $rawRoot -Recurse -File | Sort-Object FullName)
$sameSizes = @{}
foreach ($group in ($rawFiles | Group-Object Length | Where-Object Count -gt 1)) { $sameSizes[[string]$group.Name] = $true }
$records = @()
$counter = 0
foreach ($rawFile in $rawFiles) {
    $counter++
    $folder = $clipShell.Namespace($rawFile.DirectoryName)
    $item = $folder.ParseName($rawFile.Name)
    $extension = $rawFile.Extension.ToLowerInvariant()
    $kind = if ($extension -eq '.mp4') {'Video'} elseif ($extension -eq '.arw') {'Camera RAW'} else {'Image'}
    $duration = $item.ExtendedProperty('System.Media.Duration')
    $seconds = if ($duration) {[math]::Round([double]$duration / 10000000, 3)} else {$null}
    $width = $item.ExtendedProperty('System.Video.FrameWidth')
    $height = $item.ExtendedProperty('System.Video.FrameHeight')
    if (!$width) { $width = $item.ExtendedProperty('System.Image.HorizontalSize'); $height = $item.ExtendedProperty('System.Image.VerticalSize') }
    $fps = $item.ExtendedProperty('System.Video.FrameRate')
    $encoded = $item.ExtendedProperty('System.Media.DateEncoded')
    $taken = $item.ExtendedProperty('System.Photo.DateTaken')
    $hash = if ($sameSizes.ContainsKey([string]$rawFile.Length)) {(Get-FileHash -LiteralPath $rawFile.FullName -Algorithm SHA256).Hash} else {''}
    $records += [PSCustomObject]@{
        Id = ('R{0:000}' -f $counter)
        RelativePath = $rawFile.FullName.Substring($rawRoot.Length + 1).Replace('\','/')
        Kind = $kind
        Bytes = $rawFile.Length
        DurationSeconds = $seconds
        Width = $width
        Height = $height
        FPS = $(if ($fps) {[math]::Round([double]$fps / 1000, 3)} else {$null})
        EncodedDate = $(if ($encoded) {$encoded.ToString('yyyy-MM-dd HH:mm:ss')} else {''})
        PhotoDate = $(if ($taken) {$taken.ToString('yyyy-MM-dd HH:mm:ss')} else {''})
        SHA256 = $hash
        DuplicateOf = ''
    }
}
foreach ($group in ($records | Where-Object SHA256 | Group-Object SHA256 | Where-Object Count -gt 1)) {
    $first = $group.Group[0].Id
    foreach ($entry in $group.Group | Select-Object -Skip 1) { $entry.DuplicateOf = $first }
}
$records | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath (Join-Path $PSScriptRoot 'raw-media-inventory.json') -Encoding utf8
Write-Output "Inventoried $($records.Count) files; $(@($records | Where-Object DuplicateOf).Count) duplicate copies."
