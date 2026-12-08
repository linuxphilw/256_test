import os
import secrets
import string
# Note this version of argon2 is NOT the flask-argon2 ?
import argon2
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, VerificationError
import mysql.connector
from mysql.connector import errorcode
from sshtunnel import SSHTunnelForwarder
from typing import Any

ph = PasswordHasher()

# Fix this so it does not hard code the host and port

def insert_user(form_data):
    port_num = int(os.getenv("SSH_PORT", "22"))
    ssh_host = os.getenv('SSH_SERVER', '127.0.0.1')
    with (SSHTunnelForwarder((ssh_host, port_num), ssh_pkey=os.getenv('MY_SSH_KEY'), ssh_username=os.getenv('USER_NAME'),
                            remote_bind_address=("localhost", 3306)) as server):

        with mysql.connector.connect(user=os.getenv("USER_NAME"), database=os.getenv('DB_NAME'), password=os.getenv("DB_PASSWORD"),
                                      host="localhost", port=server.local_bind_port) as db1:

            # remember to validate all the form_data
            length = 30
            characters = string.ascii_letters + string.digits + "$^*"
            verifycode = ''.join(secrets.choice(characters) for _ in range(length))
            verifystatus = "pending"
            status = "good"
            userpass = form_data['user_pass']
            useremail = form_data['user_email']
            fname = form_data['first_name']
            lname = form_data['last_name']
            q1 = form_data['question_1']
            a1 = form_data['answer_1']
            q2 = form_data['question_2']
            a2 = form_data['answer_2']
            hashedpw = argon2.hash_password(userpass.encode("utf-8")).decode("utf-8")

            cursor1 = db1.cursor()
            try:
                cursor1.callproc('get_customer',(useremail,))
            except mysql.connector.Error as err:
                # user does NOT exist
                if err.errno == errorcode.ER_SIGNAL_EXCEPTION:
                    cursor1.callproc('add_customer', (fname,lname,useremail,hashedpw,status,verifycode,
                                                            verifystatus,q1, a1, q2, a2))
                    db1.commit()
                    return True
            else:
                # user does exist
                return False

def login_user(useremail: str, password: str)-> dict[str, Any]:
    port_num = int(os.getenv("SSH_PORT", "22"))
    ssh_host = os.getenv('SSH_SERVER', '127.0.0.1')
    with (SSHTunnelForwarder((ssh_host, port_num), ssh_pkey=os.getenv('MY_SSH_KEY'),
                             ssh_username=os.getenv('USER_NAME'),
                             remote_bind_address=("localhost", 3306)) as server):
        with mysql.connector.connect(user=os.getenv("USER_NAME"), database=os.getenv('DB_NAME'),
                                     password=os.getenv("DB_PASSWORD"),
                                     host="localhost", port=server.local_bind_port) as db1:
            cursor1 = db1.cursor()
            results: dict[str, Any] = {'valid_password': False}
            try:
                cursor1.callproc('get_customer',(useremail,))
            except mysql.connector.Error as err:
                # user does NOT exist
                if err.errno == errorcode.ER_SIGNAL_EXCEPTION:
                    results["error"] = "NO USER"
                    return results
                else:
                    results['error'] = "UNKNOWN ERROR"
                    return results
            else:
                for result in cursor1.stored_results():
                    row = result.fetchone()
                    if row:
                        customer_id, fname, lname, email, dateadded, hashpw, status, verifycode, verifystatus = row
                        results["customer_id"] = customer_id
                        results["fname"] = fname
                        results["lname"] = lname
                        results["email"] = email
                        results["dateadded"] = dateadded
                        # results["hashpw"] = hashpw
                        results["status"] = status
                        # results["verifycode"] = verifycode
                        results["verifystatus"] = verifystatus
                        try:
                            if not isinstance(hashpw, str):
                                raise ValueError("Invalid or missing password hash")

                            ph.verify(hashpw, password)
                            results['error'] = "None"
                            results["valid_password"] = True
                            return results
                        except (VerificationError, VerifyMismatchError):
                            results["valid_password"] = False
                            results["error"] = "Invalid password"
                            return results
                    else:
                        results["error"] = "NO USER"
                        return results

    results['error'] = "NO USER"
    return results






