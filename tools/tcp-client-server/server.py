"""
Minimal TCP server that MD5-hashes whatever a client sends and echoes the
hash back.

Listens on 0.0.0.0:5555, accepts connections (handling each on its own
thread), receives the client's message, computes its MD5 hash, and sends
the hex digest back. All output is redirected to serverlogfile.txt in the
working directory instead of the console (by original design) -- check
that file to see what happened. The server times out and exits after 20
seconds without a connection.

Author: Raven Sims
"""

import socket
import threading
import hashlib
import contextlib

IP = '0.0.0.0'
PORT = 5555

def main():

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # creating the socket
    server.bind((IP, PORT))
    server.listen(1) # setiing up listening
    server.settimeout(20)  # to break out of the connection
    print(f'[*] Listening on {IP}:{PORT}')

    while True:

        client, address = server.accept() # accepting the incoming connection
        print(f'[*] Accepted connection from {address[0]}:{address[1]}')
        client_handler = threading.Thread(target=handle_client, args=(client,)) # Thjreading to handkle multiple messages
        client_handler.start()

def handle_client(client_socket):

    with client_socket as sock:
        request = sock.recv(1024)  # buffer
        print(f'[*] Received: {request.decode("utf-8")}')
        rawHashedRequest = hashlib.md5(request).hexdigest() # MD5 hashing the incoming message
        hashedRequest = (bytes(rawHashedRequest, 'utf8'))
        print(f'[*] Hash sent: {hashedRequest.decode("utf-8")}')
        sock.send(hashedRequest) # sending back the message



#main code
if __name__ == '__main__':
    print("[+] This server will automatically close if conneciton is not recieved in 20 seconds")
    try:

        with open('serverlogfile.txt', 'a') as f:
            with contextlib.redirect_stdout(f):
                main()

    except Exception:
        print("User intrurrpted the Server")

    print("\n[+] A log file has been saved to the working directory of this script")
    print("\nScript End")
