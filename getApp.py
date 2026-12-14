import subprocess

subprocess.Popen(
    [
        "powershell.exe",
        "-NoProfile",
        "-Command",
        """
        $app = Get-StartApps |
            Where-Object { $_.Name -eq 'ChatGPT' } |
            Select-Object -First 1

        if ($app) {
            Start-Process explorer.exe "shell:AppsFolder\\$($app.AppID)"
        }
        """,
    ]
)
