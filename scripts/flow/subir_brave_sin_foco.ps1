# Sube la ventana de Brave (Cola Flow) por encima de las demás SIN robarle el foco a Leandro.
# Uso:  pwsh -NoProfile -File scripts/flow/subir_brave_sin_foco.ps1 [-Titulo Flow] [-Seco]
# Por qué (H77, 19-11): con Brave tapado por otra ventana, Cola Flow queda en «espera — pestaña detrás».
# Se destraba subiendo la ventana con SetWindowPos TOPMOST -> NOTOPMOST + SWP_NOACTIVATE (no activa,
# no mueve, no cambia tamaño) y después `seguir` (MCP cola-flow). Antes el hwnd estaba fijo (525762);
# ahora busca las ventanas visibles de brave.exe: primero las cuyo título contiene -Titulo; si ninguna,
# todas las de Brave (subirlas todas es inocuo: ninguna toma el foco).
param(
  [string]$Titulo = "Flow",
  [switch]$Seco
)

Add-Type @"
using System;
using System.Text;
using System.Collections.Generic;
using System.Runtime.InteropServices;
public class ZOrdenBrave {
  public delegate bool EnumProc(IntPtr h, IntPtr l);
  [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc cb, IntPtr l);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern int GetWindowTextLength(IntPtr h);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll")] public static extern IntPtr GetWindow(IntPtr h, uint cmd);
  [DllImport("user32.dll")] public static extern bool SetWindowPos(IntPtr h, IntPtr after, int x, int y, int cx, int cy, uint flags);
  public static List<object[]> Ventanas(HashSet<uint> pids) {
    var r = new List<object[]>();
    EnumWindows((h, l) => {
      if (!IsWindowVisible(h)) return true;
      if (GetWindow(h, 4) != IntPtr.Zero) return true;   // GW_OWNER: saltear popups con dueño
      uint pid; GetWindowThreadProcessId(h, out pid);
      if (!pids.Contains(pid)) return true;
      int n = GetWindowTextLength(h); if (n == 0) return true;
      var sb = new StringBuilder(n + 1); GetWindowText(h, sb, sb.Capacity);
      r.Add(new object[] { h, sb.ToString() });
      return true;
    }, IntPtr.Zero);
    return r;
  }
}
"@

$pids = New-Object 'System.Collections.Generic.HashSet[uint32]'
Get-Process brave -ErrorAction SilentlyContinue | ForEach-Object { [void]$pids.Add([uint32]$_.Id) }
if ($pids.Count -eq 0) { Write-Output "sin Brave abierto"; exit 2 }

$todas = [ZOrdenBrave]::Ventanas($pids)
if ($todas.Count -eq 0) { Write-Output "Brave sin ventanas visibles"; exit 2 }
$elegidas = @($todas | Where-Object { $_[1] -like "*$Titulo*" })
$criterio = "título contiene «$Titulo»"
if ($elegidas.Count -eq 0) { $elegidas = @($todas); $criterio = "ninguna con «$Titulo» -> todas las de Brave" }

# SWP_NOSIZE 0x1 | SWP_NOMOVE 0x2 | SWP_NOACTIVATE 0x10 | SWP_SHOWWINDOW 0x40
$f = 0x1 -bor 0x2 -bor 0x10 -bor 0x40
Write-Output "$($elegidas.Count) ventana(s) ($criterio):"
foreach ($v in $elegidas) {
  Write-Output ("  hwnd {0}  «{1}»" -f $v[0], $v[1])
  if ($Seco) { continue }
  # HWND_TOPMOST (-1) y enseguida HWND_NOTOPMOST (-2): queda arriba sin quedar fijada ni tomar el foco
  [void][ZOrdenBrave]::SetWindowPos($v[0], [IntPtr](-1), 0, 0, 0, 0, $f)
  [void][ZOrdenBrave]::SetWindowPos($v[0], [IntPtr](-2), 0, 0, 0, 0, $f)
}
if (-not $Seco) { Write-Output "subida(s) sin foco -> ahora `seguir` (MCP cola-flow)" }
