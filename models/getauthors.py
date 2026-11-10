import os
import mysql.connector
from sshtunnel import SSHTunnelForwarder

def getauthors(searchterm, configs):
    with (SSHTunnelForwarder((configs['SSH_SERVER'], int(configs['SSH_PORT'])), ssh_pkey=configs['MY_SSH_KEY'], ssh_username=configs['USER_NAME'], remote_bind_address=("localhost", 3306)) as server):

        with mysql.connector.connect(user=configs['USER_NAME'], database=configs['DB_NAME'], password=configs['DB_PASSWORD'],
                                      host="localhost", port=server.local_bind_port) as db1:

            cursor1 = db1.cursor(buffered=True)
            cursor1.callproc('getauthors', (searchterm,))

            # put author_list = [] here instead
            author_list = []
            for result in cursor1.stored_results():
                # print(result2.fetchall())

                for lastname, firstname, author_id in result.fetchall():
                    next_author = (author_id,f"{lastname}, {firstname}")
                    author_list.append(next_author)

            return author_list