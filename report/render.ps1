# Update the contents list and fields in Word, then export a PDF for checking.
param([string]$Doc, [string]$Pdf)
$w = New-Object -ComObject Word.Application
$w.Visible = $false
$w.DisplayAlerts = 0
try {
    $d = $w.Documents.Open($Doc)
    $null = $d.Fields.Update()
    foreach ($t in $d.TablesOfContents) { $t.Update() }
    $d.Save()
    $d.ExportAsFixedFormat($Pdf, 17)
    "pages: " + $d.ComputeStatistics(2)
    $d.Close($false)
} finally { $w.Quit() }
