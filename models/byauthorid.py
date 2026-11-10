import os
import mysql.connector
from sshtunnel import SSHTunnelForwarder
from typing import Any

# Fix this so it does not hard code the host and port

def getbooksbyauthid(searchterm, dbuser, dbpasswd, dbname, sshkey, host, sshport)-> list[dict[str, Any]]:

    with (SSHTunnelForwarder((host, sshport), ssh_pkey=sshkey, ssh_username=dbuser,
                            remote_bind_address=("localhost", 3306)) as server):

        with mysql.connector.connect(user=dbuser, database=dbname, password=dbpasswd,
                                      host="localhost", port=server.local_bind_port) as db1:

            cursor1 = db1.cursor()
            cursor1.callproc('getbooksbyauthid', (searchterm,))

            booklist: list[dict[str, Any]] = []  # needs to be moved before for loop

            for result in cursor1.stored_results():
                # print(result2.fetchall())


                for book_id,title, isbn, isbn13, pubyear, pubname in result.fetchall():
                    next_book = {'book_id': book_id, 'title': title, 'isbn': isbn,
                                 'isbn13': isbn13, 'pubyear': pubyear, 'pubname': pubname}
                    booklist.append(next_book)

            return booklist