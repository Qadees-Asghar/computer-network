# Healthcare file transfer (Part 2)

Clients upload and download sample diagnostic reports through a server. Plain Python sockets, TCP port 5039, Python 3.10 or later, nothing to install.

| File | Purpose |
|---|---|
| `server.py` | Runs on one device, one thread per client |
| `client.py` | Runs on every other device |
| `protocol.py` | Port, message format, sending, receiving and checks. Both programs need it. |
| `make_samples.py` | Creates fictional 1 MB and 50 MB test files |
| `PROTOCOL.md` | Message table, reason for TCP, failures |
| `tests/test_app.py` | 15 automatic tests: `python tests/test_app.py` |

## Run it

All devices must be on the same home Wi-Fi or phone hotspot. Do not use the university network without permission.

**Server device**

```powershell
python server.py
```

It prints its address, for example `Server ready on 192.168.1.10 port 5039`. If Windows asks about the firewall, allow it. Received files are in `server_files/`.

**Each client device** needs `client.py` and `protocol.py`:

```powershell
python client.py 192.168.1.10 --name Laboratory --condition "home wifi"
```

Commands: `list`, `upload <path>`, `download <name>`, `help`, `quit`. Downloads go to `downloads/`. On an Android phone, run the same two files in Termux or Pydroid 3.

## If a client gets "No answer"

1. Check that both devices are on the same network, and use the address the server printed, not 127.0.0.1.
2. The server's firewall is probably blocking the port. Open PowerShell as administrator on the server device and run:

```powershell
New-NetFirewallRule -DisplayName "Healthcare File Transfer" -Direction Inbound -Protocol TCP -LocalPort 5039 -RemoteAddress LocalSubnet -Action Allow
```

3. After the demo, remove it with `Remove-NetFirewallRule -DisplayName "Healthcare File Transfer"`.

## Change the port

Use `--port 5040` on the server and every client, or change `X` in `protocol.py` on every device.

## Measurements (guideline 6.3)

Run `python make_samples.py` on a client. In each of two conditions, upload and download both files at least three times, with a different `--condition` text. The server refuses a name it already has, so delete or rename the copy in `server_files/` between uploads. Every result is added to `transfers.csv` on the client, ready for a table and graph in Excel. Also run `ping -n 50 <server>` and iperf3 in each condition.

Upload time ends when the server confirms the SHA-256. Download time ends when the last byte arrives.

## Wireshark (guideline 6.4)

Capture on the client's Wi-Fi interface with the filter `tcp.port == 5039`, then upload `lab_report.txt`. Mark the three handshake packets, the `UPLOAD` line (readable in the packet bytes), and the FIN packets after `quit`.
