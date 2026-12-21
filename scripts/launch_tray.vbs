Option Explicit
Dim fso, shell, scriptDir, psScript, psExe, extraArgs, i, arg, cmd
Set fso = CreateObject("Scripting.FileSystemObject")
Set shell = CreateObject("WScript.Shell")

scriptDir = fso.GetParentFolderName(WScript.ScriptFullName)
psScript = fso.BuildPath(scriptDir, "tray_app.ps1")

' Prefer Windows PowerShell 5.1 (fast WinForms cold start, zero extra dependencies)
psExe = shell.ExpandEnvironmentStrings("%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe")
If Not fso.FileExists(psExe) Then
  psExe = "powershell.exe"
End If

extraArgs = ""
For i = 0 To WScript.Arguments.Count - 1
  arg = WScript.Arguments(i)
  If arg = "--open" Or arg = "-OpenBrowser" Then
    extraArgs = extraArgs & " -OpenBrowser"
  ElseIf arg = "--stop" Or arg = "-Stop" Then
    extraArgs = extraArgs & " -Stop"
  ElseIf arg = "--port" And i + 1 < WScript.Arguments.Count Then
    i = i + 1
    extraArgs = extraArgs & " -Port " & WScript.Arguments(i)
  End If
Next

cmd = """" & psExe & """ -NoProfile -NonInteractive -ExecutionPolicy Bypass -WindowStyle Hidden -File """ & psScript & """" & extraArgs
shell.Run cmd, 0, False
