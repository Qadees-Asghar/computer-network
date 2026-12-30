# Protocol description

**Transport:** TCP, port 5039 (5000 + X, X = 39). One connection per client.

**Format:** each message is one line of UTF-8 text ending with a newline, at most 1024 bytes. File contents follow a header as raw bytes. The header carries the size, so the receiver knows exactly where the file ends.

## Messages from the client

| Message | Fields | Example | What the server does |
|---|---|---|---|
| HELLO | client name | `HELLO Laboratory` | Uses the name in its log, answers `OK` |
| LIST | none | `LIST` | Sends `FILES` and one line per file |
| UPLOAD | size, SHA-256, file name | `UPLOAD 109 9f2c...e1 lab_report.txt` | Checks the header, answers `READY` or `ERROR` |
| file bytes | exactly `size` bytes | raw bytes | Saves them, compares the SHA-256, answers `OK` or `ERROR` |
| DOWNLOAD | file name | `DOWNLOAD lab_report.txt` | Sends `FILE` and the bytes, or `ERROR` |
| QUIT | none | `QUIT` | Answers `OK` and closes |

## Messages from the server

| Message | Fields | Example | What the client does |
|---|---|---|---|
| OK | text | `OK file saved, SHA-256 matches` | Shows the result |
| READY | none | `READY` | Starts sending the file bytes |
| FILES | count, then one `size name` line each | `FILES 2` | Reads that many lines and prints them |
| FILE | size, SHA-256, file name | `FILE 109 9f2c...e1 lab_report.txt` | Receives `size` bytes and compares the SHA-256 |
| ERROR | reason | `ERROR file not found` | Shows the reason, the connection stays open |

The file name is always the last field because it may contain spaces.

## Upload, step by step

```
client                                   server
  |---- TCP handshake (SYN, SYN-ACK, ACK) --|
  |---- HELLO Laboratory ------------------>|
  |<--- OK welcome -------------------------|
  |---- UPLOAD size sha256 name ----------->|  checks name, size, duplicate
  |<--- READY ------------------------------|
  |==== file bytes ========================>|  saves and calculates SHA-256
  |<--- OK file saved, SHA-256 matches -----|
  |---- QUIT ------------------------------>|
  |<--- OK goodbye -------------------------|
  |---- connection closes (FIN, ACK) -------|
```

## Why TCP

A medical report is useless if even one byte is missing or out of order. TCP numbers the bytes, resends lost segments, delivers them in order, and slows down when the receiver or network is busy. With UDP we would have to build all of that ourselves. The cost is the handshake and some waiting, which does not matter for files.

TCP is a stream, with no message boundaries. One `recv` can return half a message or two messages. That is why text messages end with a newline and files carry their size.

SHA-256 is checked as well, because TCP's 16-bit checksum is weak and does not cover mistakes made while reading or writing the disk.

## Failures

| What goes wrong | What happens |
|---|---|
| Server is off | Client shows "no server is running" or "No answer", and offers to try again |
| Wrong address | Client shows "is not a valid address" or "No answer" |
| Client disconnects during an upload | Server deletes the partial file, logs it, and keeps serving the others |
| Server stops while a client is connected | Client shows "Connection lost" and can reconnect |
| File damaged on the way | Receiver deletes it and reports that the SHA-256 does not match |
| Wrong command, missing file, file name already used | A clear message, and the connection stays open |
| File name with a path, such as `../server.py` | Refused, so nobody can reach files outside the shared folder |
| No data for 30 s in a transfer, or 10 minutes idle | Server closes that client only |

## Limits

There are no passwords and no encryption, so anyone on the network can read the traffic. Use fictional files only. A real hospital would need TLS and user accounts. Maximum file size is 500 MB.
