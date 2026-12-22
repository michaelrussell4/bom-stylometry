"""Batch OCR runner using Windows built-in WinRT OcrEngine (en-US).

Runs in a single persistent PowerShell 5.1 process for speed and writes
checkpointed JSONL ({page_num, text}) so interrupted runs resume cleanly.
"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

_PS_WINRT_OCR_SCRIPT = r"""
param(
  [Parameter(Mandatory=$true)][string]$ImageDir,
  [Parameter(Mandatory=$true)][string]$OutJsonl,
  [Parameter(Mandatory=$true)][string]$Pattern
)
$ErrorActionPreference = 'Stop'

Add-Type -AssemblyName System.Runtime.WindowsRuntime
$asTaskGeneric = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {
  $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1'
})[0]

function Await($WinRtTask, $ResultType) {
  $asTask = $asTaskGeneric.MakeGenericMethod($ResultType)
  $netTask = $asTask.Invoke($null, @($WinRtTask))
  $netTask.Wait(-1) | Out-Null
  return $netTask.Result
}

[Windows.Storage.StorageFile, Windows.Storage, ContentType=WindowsRuntime] | Out-Null
[Windows.Storage.Streams.IRandomAccessStream, Windows.Storage.Streams, ContentType=WindowsRuntime] | Out-Null
[Windows.Graphics.Imaging.BitmapDecoder, Windows.Graphics.Imaging, ContentType=WindowsRuntime] | Out-Null
[Windows.Graphics.Imaging.SoftwareBitmap, Windows.Graphics.Imaging, ContentType=WindowsRuntime] | Out-Null
[Windows.Media.Ocr.OcrEngine, Windows.Foundation, ContentType=WindowsRuntime] | Out-Null
[Windows.Media.Ocr.OcrResult, Windows.Foundation, ContentType=WindowsRuntime] | Out-Null

$engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()
if ($null -eq $engine) {
  $lang = New-Object Windows.Globalization.Language("en-US")
  $engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromLanguage($lang)
}
if ($null -eq $engine) { throw "Could not create WinRT OcrEngine for en-US" }

# Load already-processed pages for resume support
$done = @{}
if (Test-Path -LiteralPath $OutJsonl) {
  Get-Content -LiteralPath $OutJsonl -Encoding UTF8 | ForEach-Object {
    if ($_.Trim()) {
      try {
        $obj = $_ | ConvertFrom-Json
        $done[[int]$obj.page] = $true
      } catch {}
    }
  }
}

$files = Get-ChildItem -LiteralPath $ImageDir -Filter $Pattern | Sort-Object Name
$utf8NoBom = New-Object System.Text.UTF8Encoding($false)
$sw = New-Object System.IO.StreamWriter($OutJsonl, $true, $utf8NoBom)
$sw.AutoFlush = $false
$count = 0
$total = $files.Count
$t0 = Get-Date

try {
  foreach ($f in $files) {
    $m = [regex]::Match($f.BaseName, '(\d+)$')
    $pageNum = if ($m.Success) { [int]$m.Groups[1].Value } else { $count + 1 }
    if ($done.ContainsKey($pageNum)) {
      $count++
      continue
    }
    $sfile = Await ([Windows.Storage.StorageFile]::GetFileFromPathAsync($f.FullName)) ([Windows.Storage.StorageFile])
    $stream = Await ($sfile.OpenAsync([Windows.Storage.FileAccessMode]::Read)) ([Windows.Storage.Streams.IRandomAccessStream])
    try {
      $decoder = Await ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($stream)) ([Windows.Graphics.Imaging.BitmapDecoder])
      $bitmap = Await ($decoder.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap])
      try {
        $ocrResult = Await ($engine.RecognizeAsync($bitmap)) ([Windows.Media.Ocr.OcrResult])
        # Preserve line structure (critical for running-header & verse-number stripping)
        $lineTexts = @()
        foreach ($line in $ocrResult.Lines) {
          $lineTexts += $line.Text
        }
        $joined = ($lineTexts -join "`n")
        $rec = [PSCustomObject]@{
          page = $pageNum
          file = $f.Name
          text = $joined
        } | ConvertTo-Json -Compress
        $sw.WriteLine($rec)
      } finally {
        $bitmap.Dispose()
      }
    } finally {
      $stream.Dispose()
    }
    $count++
    if ($count % 25 -eq 0 -or $count -eq $total) {
      $sw.Flush()
      $elapsed = [math]::Round(((Get-Date) - $t0).TotalSeconds, 1)
      Write-Output "PROGRESS $count/$total elapsed=${elapsed}s"
    }
  }
} finally {
  $sw.Flush()
  $sw.Close()
}
"""


def run_winrt_ocr_batch(
    image_dir: Path,
    out_jsonl: Path,
    pattern: str = "page_*.png",
    script_path: Path | None = None,
) -> dict[int, str]:
    """Batch-OCR all matching images in image_dir using Windows WinRT OcrEngine."""
    out_jsonl.parent.mkdir(parents=True, exist_ok=True)
    ps_file = script_path or (out_jsonl.parent / "_run_winrt_ocr.ps1")
    ps_file.write_text(_PS_WINRT_OCR_SCRIPT, encoding="utf-8")

    cmd = [
        "powershell",
        "-NoProfile",
        "-ExecutionPolicy",
        "Bypass",
        "-File",
        str(ps_file),
        "-ImageDir",
        str(image_dir),
        "-OutJsonl",
        str(out_jsonl),
        "-Pattern",
        pattern,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(
            f"WinRT OCR failed (rc={proc.returncode}):\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
        )
    if proc.stdout.strip():
        for line in proc.stdout.strip().splitlines()[-10:]:
            print("  [WinRT OCR]", line)

    results: dict[int, str] = {}
    with out_jsonl.open("r", encoding="utf-8") as fp:
        for line in fp:
            if line.strip():
                rec = json.loads(line)
                results[int(rec["page"])] = rec["text"]
    return results
