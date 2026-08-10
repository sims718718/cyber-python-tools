"""
TCP client for the tcp-client-server pair.

Connects to a server on the same host at port 5555, sends a randomly
chosen word, and prints the MD5 hash the server sends back. Attempts a
connection inside a loop that allows up to 10 iterations, but exits the
program immediately on any error (`sys.exit(err)`) -- so in practice it
never retries past the first failure. All output is redirected to
clientlogfile.txt in the working directory instead of the console (by
original design) -- check that file to see what happened.

Author: Raven Sims
"""

import socket           # Import Python Standard Socket Library
import sys
import random
import contextlib

print("Client Application")
print("Establish a connection to a server")
print("Available on the same host using PORT 5555")

PORT = 5555         # Port Number of Server


def main():
    for i in range(10):
        try:
            # Create a Socket
            clientSocket = socket.socket()

            # Get my local host address
            localHost = socket.gethostname()

            print("\nAttempt Connection to: ", localHost, PORT)

            clientSocket.connect((localHost, PORT))

            # Sending message if there was a connection
            print("Socket Connected ...")

            words = ['stuff', 'we','are', 'Hello', 'Goodbye', 'world']
            try:
                    randomWord = random.choice(words)
                    print("Sending Message to Server:", randomWord)
                    clientSocket.send(bytes(randomWord, 'utf8'))


            finally:
                    data = clientSocket.recv(4096)
                    print('Recieved', repr(data))


        except Exception as err:
            sys.exit(err)

if __name__ == '__main__':
    with open('clientlogfile.txt', 'a') as f:
        with contextlib.redirect_stdout(f):
            main()
    print("\n[+] A log file has been saved to the working directory of this script")
    print("\nScript End")
