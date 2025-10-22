#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

#include <sys/types.h>
#include <sys/socket.h>

#include <netinet/in.h>

int main(void) {

    int network_socket; // creating my socket! similar to py
    network_socket = socket(AF_INET, SOCK_STREAM, 0);

    struct sockaddr_in server_address; // this is what i want to CONNECT to!!
    server_address.sin_family = AF_INET;
    server_address.sin_port = htons(9999); // conversion function so that struct can understand portnum
    server_address.sin_addr.s_addr = INADDR_ANY; // sin_addr IS a structure itself holding the addr (s_addr) we wanna get to
    // inaddr_any is a shortcut for trying to use our private address, 0.0.0.0


    int connection_status = connect(network_socket, (struct sockaddr *) &server_address, sizeof(server_address)); 
    // that * is a pointer to the struct sockaddr so we're not just throwing bytes onto server_address
    // int connection_status can be used for primitive error handling

    if (connection_status == -1){
        printf("There was an error making a connection to the remote socket. \n\n");
    }


    // receive data we might get back from server (client.recv(1024).decode? like python) 
    char server_response[256];
    recv(network_socket, &server_response, sizeof(server_response), 0);

    // print what we get back

    printf("Server response: %s\n\n", server_response);
    
    // close it out!

    close(network_socket);



    return 0;
}

// issue here, still not familiar with the passing of addresses & casting of the POINTER to a struct onto address