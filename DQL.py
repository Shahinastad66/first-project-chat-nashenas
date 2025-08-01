import mysql.connector
from Config import config

def get_user_data(cid) :
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor(dictionary=True)
    cursor.execute("select * from user where cid = %s",(cid,))
    data = cursor.fetchone()
    connection.commit()
    cursor.close()
    connection.close()
    return data


def get_all_user_data() :
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor(dictionary=True)
    cursor.execute("select * from user")
    data = cursor.fetchall()
    connection.commit()
    cursor.close()
    connection.close()
    return data

def get_chat_data_from_user(user1_cid,user2_cid) :
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor(dictionary=True)
    cursor.execute("select * from chat where user1_cid = %s and user2_cid = %s ",(user1_cid,user2_cid))
    data = cursor.fetchone()
    connection.commit()
    cursor.close()
    connection.close()
    return data

def get_message_data(cid_sender,mid_sender) :
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor(dictionary=True)
    cursor.execute("select * from message where cid_sender = %s and mid_sender = %s",(cid_sender,mid_sender))
    data = cursor.fetchone()
    connection.commit()
    cursor.close()
    connection.close()
    return data
