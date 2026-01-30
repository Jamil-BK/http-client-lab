# Name: Jamil Khalil
# Student ID: N01752206
# Course: Computer Networks
# Description: Simple HTTP client using Python sockets

from socket import *

# Server details (HTTP over TCP)
server_name = 'gaia.cs.umass.edu'
server_port = 80

# 1. Create a TCP socket using IPv4
client_socket = socket(AF_INET, SOCK_STREAM)

# 2. Connect to the remote web server
client_socket.connect((server_name, server_port))

# 3. Prepare HTTP GET request (CRLF required by HTTP protocol)
request = "GET /kurose_ross/interactive/index.php HTTP/1.1\r\nHost: gaia.cs.umass.edu\r\n\r\n"

# 4. Send the HTTP request to the server
client_socket.send(request.encode())

# 5. Receive the HTTP response from the server
response = client_socket.recv(4096)

# 6. Decode and display the response
print(response.decode())

# 7. Close the TCP connection
client_socket.close()
