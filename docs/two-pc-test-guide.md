# Two-PC test guide: Healthcare file transfer app

This guide is for testing Part 2 on two Windows PCs after downloading the project from GitHub. One PC is the **server** and the other is the **client**. Run every step on both PCs unless it says otherwise. All commands are for **PowerShell**: press Start, type `PowerShell` and open it.

## 1. Download the project (both PCs)

1. Open the repository page on GitHub.
2. Press the green **Code** button, then **Download ZIP**.
3. Open your Downloads folder, right-click `computer-network-main.zip` and choose **Extract All**, then **Extract**.
4. Move the folder somewhere short, for example `C:\project`, so the path is easy to type. The commands below assume `C:\project\computer-network-main`.

## 2. Check or update Python (both PCs)

The app needs **Python 3.10 or newer**. Nothing else has to be installed.

1. Check what is installed:
   ```powershell
   python --version
   ```
   If it prints `Python 3.10` or higher, go to section 3.
2. If it prints an older version, update it:
   ```powershell
   winget upgrade -e --id Python.Python.3.13
   ```
3. If it says Python was not found, or the Microsoft Store opens, install it:
   ```powershell
   winget install -e --id Python.Python.3.13
   ```
4. **Close PowerShell and open it again**, then run `python --version` once more.

**If winget is not available:** download the Windows installer from python.org (Downloads, then the latest Python 3 release). Run it and **tick "Add python.exe to PATH"** on the first screen, then press Install Now. Close and reopen PowerShell.

**If python still opens the Microsoft Store:** open Settings, Apps, Advanced app settings, App execution aliases, and turn off both "python.exe" and "python3.exe". Or use `py` instead of `python` in every command below.

## 3. Check the app works on each PC (both PCs)

```powershell
cd C:\project\computer-network-main\file-transfer
```
```powershell
python tests/test_app.py
```

It should end with `Ran 15 tests` and `OK`. This only tests the app on one PC; the real test is sections 4 to 7.

## 4. Connect both PCs to the same network

Join both PCs to the **same Wi-Fi or the same phone hotspot**. A phone hotspot is the safest choice: some university and office Wi-Fi networks block devices from reaching each other.

## 5. Start the server (server PC)

1. Allow the app through the firewall. Open PowerShell **as administrator** (right-click PowerShell, Run as administrator) and run:
   ```powershell
   New-NetFirewallRule -DisplayName "Healthcare File Transfer" -Direction Inbound -Protocol TCP -LocalPort 5039 -RemoteAddress LocalSubnet -Action Allow
   ```
2. In a normal PowerShell window, start the server:
   ```powershell
   cd C:\project\computer-network-main\file-transfer
   ```
   ```powershell
   python server.py
   ```
3. It prints a line like `Server ready on 192.168.43.20 port 5039`. **Write down that address.** Leave this window open: closing it stops the server.

If it shows no address, run `ipconfig` and use the **IPv4 Address** of the Wi-Fi adapter.

## 6. Run the client (client PC)

1. Make the test files (1 MB and 50 MB):
   ```powershell
   cd C:\project\computer-network-main\file-transfer
   ```
   ```powershell
   python make_samples.py
   ```
2. Check the client can reach the server. Use the address from step 5:
   ```powershell
   ping 192.168.43.20
   ```
3. Start the client:
   ```powershell
   python client.py 192.168.43.20 --name Laboratory --condition "phone hotspot"
   ```
4. At the client prompt, try each command:

   | Type this | What should happen |
   |---|---|
   | `list` | Shows the files on the server (empty at first) |
   | `upload samples/lab_report.txt` | Progress bar, then "Upload complete: file saved, SHA-256 matches" |
   | `upload samples/scan_1MB.bin` | Same, with the time and speed |
   | `list` | Both files now listed |
   | `download lab_report.txt` | "Download complete: SHA-256 matches", saved in `downloads/` |
   | `help` | Shows the commands |
   | `quit` | Says goodbye and closes |

The server window logs every connection, upload and download.

## 7. Tests to show the instructor

1. **Two clients at once.** Open a second PowerShell window on the client PC (or use a third device) and start another client with a different name, for example `--name Pharmacy`. Both can list and upload at the same time.
2. **Client disconnects.** Start uploading `samples/scan_50MB.bin`, then close the client window. The server logs the disconnect and keeps serving the other client. No broken file is left in `server_files/`.
3. **Server off.** Stop the server with Ctrl+C, then start a client. It says no server is running and asks "Try again?". Start the server again and answer `y`.
4. **Wrong requests.** Try `download missing.txt` and `upload samples/lab_report.txt` a second time. The server refuses both with a clear message and the client keeps running.

Take screenshots of the server window and both client windows for the report.

## 8. Measurements for the report (client PC)

Do these in **two conditions**, for example the client next to the hotspot and then in another room. Change the `--condition` text each time.

1. Ping 50 times and note minimum, average, maximum and loss:
   ```powershell
   ping -n 50 192.168.43.20
   ```
2. Upload and download `samples/scan_1MB.bin` and `samples/scan_50MB.bin` three times each. Every time is saved in `transfers.csv` in the `file-transfer` folder. The server refuses a name it already has, so delete the file from the server's `server_files` folder before uploading it again.
3. Optional, iperf3: download iperf3 for Windows, unzip it, and run `iperf3 -s` on the server PC. On the client run `iperf3 -c 192.168.43.20 -t 10` for TCP and `iperf3 -c 192.168.43.20 -u -b 50M -t 10` for UDP. The server PC also needs port 5201 allowed in its firewall.

Only real numbers from your own devices go in the report.

## 9. Clean up (server PC)

Remove the firewall rule when you are done. In PowerShell as administrator:

```powershell
Remove-NetFirewallRule -DisplayName "Healthcare File Transfer"
```

## 10. If something goes wrong

| Problem | Fix |
|---|---|
| `python` is not recognised | Python is not on PATH. Reinstall and tick "Add python.exe to PATH", or use `py`. |
| `No answer from ...` | Same Wi-Fi on both PCs? Right address? Firewall rule added on the server? |
| `no server is running on ...` | Start `server.py` first, and check the address and port. |
| `Cannot use port 5039` | A server is already running. Close the other window or restart the PC. |
| Ping fails but both are on the same Wi-Fi | The network blocks devices from each other. Use a phone hotspot. |
| `file not found` on upload | Run the client from the `file-transfer` folder, and run `make_samples.py` first. |
