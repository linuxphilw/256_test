import os
import mysql.connector
from sshtunnel import SSHTunnelForwarder

def getbooksbyauthid(searchterm, dbuser, dbpasswd, dbname):
    ssh_key = os.getenv('MY_SSH_KEY')
    with (SSHTunnelForwarder(("nbtl.mesacc.edu", 787), ssh_pkey=ssh_key, ssh_username=dbuser,
                            remote_bind_address=("localhost", 3306)) as server):

        with mysql.connector.connect(user=dbuser, database=dbname, password=dbpasswd,
                                      host="localhost", port=server.local_bind_port) as db1:

            cursor1 = db1.cursor(buffered=True)
            cursor1.callproc('getbooksbyauthid', (searchterm,))
            for result in cursor1.stored_results():
                # print(result2.fetchall())
                booklist = []
                for book_id,title,isbn,isbn13,pubyear,pubname in result.fetchall():
                    next_book = {'book_id': book_id, 'title': title, 'isbn': isbn,
                                 'isbn13': isbn13, 'pubyear': pubyear, 'pubname': pubname}
                    booklist.append(next_book)

            return booklist