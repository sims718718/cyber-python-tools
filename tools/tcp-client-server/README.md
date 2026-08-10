# tcp-client-server

A minimal TCP client/server pair demonstrating socket programming: the server
MD5-hashes whatever a client sends it and echoes the hash back.

## What it does

### server.py

Listens on `0.0.0.0:5555`. For each incoming connection (handled on its own
thread), it receives the client's message, computes its MD5 hash, and sends
the hex digest back to the client. The server times out and exits if no
connection is received within 20 seconds.

### client.py

Connects to a server on the same host at port `5555`, sends one randomly
chosen word from a small fixed word list, and prints the hash the server
sends back. It attempts a connection inside a loop that allows up to 10
iterations, but any error (including a failed connection) exits the
program immediately via `sys.exit(err)` -- so in practice it never retries
past the first failure.

Both scripts redirect their own stdout into a log file instead of printing
to the console (this is how the original scripts were written) -- the
console will show nothing while they run; check the log file afterward.

## Usage

In one terminal, start the server:

```bash
python server.py
```

In a second terminal (same host), run the client:

```bash
python client.py
```

The server prints nothing to the console -- check `serverlogfile.txt` in
this directory afterward to see the connection it accepted, the message it
received, and the hash it sent back. Likewise, check `clientlogfile.txt` to
see the word the client sent and the hash it received.

Example `clientlogfile.txt` contents after a successful run:

```
Attempt Connection to:  <hostname> 5555
Socket Connected ...
Sending Message to Server: Hello
Recieved b'8b1a9953c4611296a827abf8c47804d7'
```

And the corresponding `serverlogfile.txt`:

```
[*] Listening on 0.0.0.0:5555
[*] Accepted connection from 127.0.0.1:<port>
[*] Received: Hello
[*] Hash sent: 8b1a9953c4611296a827abf8c47804d7
```

Both log files are append-mode and runtime-generated -- they are not
committed to this repository (see `.gitignore`).

## Requirements

No external dependencies. Uses only the Python standard library (`socket`,
`threading`, `hashlib`, `contextlib`, `random`, `sys`).

## Author

Raven Sims
