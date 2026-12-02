Add-Type -AssemblyName System.Runtime.WindowsRuntime
$asTaskGeneric = [System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {
    $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1'
} | Select-Object -First 1
function AwaitTask($WinRtTask, $ResultType) {
    $asTask = $asTaskGeneric.MakeGenericMethod($ResultType)
    $netTask = $asTask.Invoke($null, @($WinRtTask))
    $netTask.Wait(-1) | Out-Null
    return $netTask.Result
}
[Windows.Storage.StorageFile, Windows.Storage, ContentType = WindowsRuntime] | Out-Null
[Windows.Media.Ocr.OcrEngine, Windows.Foundation, ContentType = WindowsRuntime] | Out-Null
[Windows.Graphics.Imaging.BitmapDecoder, Windows.Graphics.Imaging, ContentType = WindowsRuntime] | Out-Null
$engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()
$images = Get-ChildItem -Path 'd:\tin\wewin-ielts\docs\cambridge_13_split\renders' -Filter '*.png' |
    Where-Object { [int]($_.BaseName -replace '\D','') -ge 11 -and [int]($_.BaseName -replace '\D','') -le 95 } |
    Sort-Object { [int]($_.BaseName -replace '\D','') }
$writer = [System.IO.StreamWriter]::new('d:\tin\wewin-ielts\docs\cambridge_13_split\Cambridge_13_Lines_OCR.txt', $false, [System.Text.Encoding]::UTF8)
try {
    foreach ($img in $images) {
        $file = AwaitTask ([Windows.Storage.StorageFile]::GetFileFromPathAsync($img.FullName)) ([Windows.Storage.StorageFile])
        $stream = AwaitTask ($file.OpenAsync([Windows.Storage.FileAccessMode]::Read)) ([Windows.Storage.Streams.IRandomAccessStream])
        $decoder = AwaitTask ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($stream)) ([Windows.Graphics.Imaging.BitmapDecoder])
        $bitmap = AwaitTask ($decoder.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap])
        $res = AwaitTask ($engine.RecognizeAsync($bitmap)) ([Windows.Media.Ocr.OcrResult])
        $writer.WriteLine("===== PAGE " + $img.BaseName + " =====")
        foreach ($line in $res.Lines) { $writer.WriteLine($line.Text) }
        $writer.WriteLine()
        $stream.Dispose()
    }
} finally { $writer.Dispose() }
Write-Host "Done line-by-line OCR"
