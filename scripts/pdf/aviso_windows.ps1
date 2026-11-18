# aviso_windows.ps1 - aviso de Windows (toast) para fabrica.py. Sin ventana, sin modulos; si falla, calla.
#   powershell -NoProfile -WindowStyle Hidden -File aviso_windows.ps1 -Titulo "..." -Texto "..."
# Va por archivo (-File), nunca por -Command/-EncodedCommand: un comando largo en la linea dispara al antivirus.
param([string]$Titulo = "Fabrica de PDFs", [string]$Texto = "")
try {
    [Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] | Out-Null
    [Windows.Data.Xml.Dom.XmlDocument, Windows.Data.Xml.Dom.XmlDocument, ContentType = WindowsRuntime] | Out-Null
    $t = [System.Security.SecurityElement]::Escape($Titulo)
    $x = [System.Security.SecurityElement]::Escape($Texto)
    $doc = New-Object Windows.Data.Xml.Dom.XmlDocument
    $doc.LoadXml("<toast><visual><binding template='ToastGeneric'><text>$t</text><text>$x</text></binding></visual></toast>")
    $app = '{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}\WindowsPowerShell\v1.0\powershell.exe'
    [Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier($app).Show(
        [Windows.UI.Notifications.ToastNotification]::new($doc))
} catch { }
