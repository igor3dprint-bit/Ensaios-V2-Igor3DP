# v3.3: PNG 1000 DPI a partir dos SVG de laser\v3.3 (placa 82 x 62 mm). Mesmo metodo do png.ps1.
Add-Type -AssemblyName System.Drawing
$edge = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
$dir = Join-Path $PSScriptRoot 'laser\v3.3'
$pw = [int](81.9912 / 25.4 * 1000); $ph = [int](61.976 / 25.4 * 1000)
$jobs = @(
  @{svg='1 - COBRE BAIXO (espelhado, negativo).svg'; png='PNG 1 - COBRE BAIXO - USAR ESTE (espelhado).png'},
  @{svg='2 - COBRE CIMA (normal, negativo).svg';     png='PNG 2 - COBRE CIMA - USAR ESTE (normal).png'},
  @{svg='3 - TEXTOS CIMA (normal).svg';              png='PNG 3 - TEXTOS CIMA - USAR ESTE (normal).png'}
)
foreach ($j in $jobs) {
  $url = 'file:///' + (Join-Path $dir $j.svg).Replace('\','/').Replace(' ','%20')
  $html = "$env:TEMP\laser_v.html"; $shot = "$env:TEMP\laser_shot.png"
  [IO.File]::WriteAllText($html, "<html><body style='margin:0;background:#fff'><img src='$url' style='width:${pw}px;height:${ph}px;display:block'></body></html>")
  Remove-Item $shot -ErrorAction SilentlyContinue
  Start-Process $edge -ArgumentList '--headless','--disable-gpu',"--window-size=$pw,$ph","--screenshot=$shot","file:///$($html.Replace('\','/'))" -Wait
  $img = [Drawing.Bitmap]::FromFile($shot); $bmp = New-Object Drawing.Bitmap $img; $img.Dispose()
  $bmp.SetResolution(1000, 1000)
  $bmp.Save((Join-Path $dir $j.png), [Drawing.Imaging.ImageFormat]::Png); $bmp.Dispose()
}
Get-ChildItem $dir -Filter *.png | Select-Object Name, Length
