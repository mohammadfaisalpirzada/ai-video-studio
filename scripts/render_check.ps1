param(
    [string]$Output = "out/final.mp4",
    [switch]$SkipCheck
)

$ErrorActionPreference = "Stop"

$outDir = Split-Path -Parent $Output
if ($outDir -and -not (Test-Path $outDir)) {
    New-Item -ItemType Directory -Path $outDir -Force | Out-Null
}

if (-not $SkipCheck) {
    Write-Host "Running HyperFrames composition check..."
    npx hyperframes check
    if ($LASTEXITCODE -ne 0) {
        throw "HyperFrames check failed. Fix composition errors before rendering."
    }
}

Write-Host "Rendering composition to $Output..."
npx hyperframes render -o $Output
if ($LASTEXITCODE -ne 0) {
    throw "HyperFrames render failed."
}

Write-Host "Verifying rendered output with ffprobe..."
ffprobe -v error -show_entries format=duration,size,bit_rate -show_entries stream=codec_name,width,height,r_frame_rate -of default=noprint_wrappers=1 $Output
if ($LASTEXITCODE -ne 0) {
    throw "ffprobe verification failed."
}

Write-Host "Render and verification completed: $Output"
