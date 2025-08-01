import mysql.connector
from Config import config

def add_user(cid,name,first_name,lat,long,age,city,gender,chat_with_cid,last_name=None,user_name=None,photo_mid_in_channel=None,invit_link = None ) :
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()
    cursor.execute("insert into user(cid,name,first_name,photo_mid_in_channel,chat_with_cid,last_name,user_name,age,city,gender,lat,`long`) values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(cid,name,first_name,photo_mid_in_channel,chat_with_cid,last_name,user_name,age,city,gender,lat,long))
    connection.commit()
    cursor.close()
    connection.close()

def change_photo(new_mid,cid) :
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()
    cursor.execute("update user set photo_mid_in_channel = %s where cid = %s",(new_mid,cid))
    connection.commit()
    cursor.close()
    connection.close()

def change_chat(cid,second_user_cid=None):
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()
    cursor.execute("update user set chat_with_cid  = %s where cid = %s",(second_user_cid,cid))
    connection.commit()
    cursor.close()
    connection.close()

def change_name(new_name,cid) :
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()
    cursor.execute("update user set name = %s where cid = %s",(new_name,cid))
    connection.commit()
    cursor.close()
    connection.close()

def change_age(new_age,cid) :
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()
    cursor.execute("update user set age = %s where cid = %s",(new_age,cid))
    connection.commit()
    cursor.close()
    connection.close()

def change_city(new_city,cid) :
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()
    cursor.execute("update user set city = %s where cid = %s",(new_city,cid))
    connection.commit()
    cursor.close()
    connection.close()


def change_gender(new_gender,cid) :
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()
    cursor.execute("update user set gender = %s where cid = %s",(new_gender,cid))
    connection.commit()
    cursor.close()
    connection.close()

def add_chat(user1_cid,user2_cid,user_blocker_cid = None,user_blocked_cid = None,chat_status = "active") :
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()
    cursor.execute("insert into chat(user1_cid,user2_cid,user_blocker_cid,user_blocked_cid,chat_status) values(%s,%s,%s,%s,%s)",(user1_cid,user2_cid,user_blocker_cid,user_blocked_cid,chat_status))
    connection.commit()
    cursor.close()
    connection.close()
    
def change_status(new_chat_status,user_blocker_cid,user_blocked_cid,user1_cid,user2_cid) :
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()
    cursor.execute("update chat set chat_status = %s ,user_blocker_cid = %s, user_blocked_cid = %s where  user1_cid = %s and user2_cid = %s",(new_chat_status,user_blocker_cid,user_blocked_cid,user1_cid,user2_cid))
    connection.commit()
    cursor.close()
    connection.close()    

def add_message(cid_sender,cid_reciver,mid_sender,chat_id,message_type="text",message_status = "unsent") :
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()
    cursor.execute("insert into message(cid_sender,cid_reciver,mid_sender,chat_id,message_type,message_status) values(%s,%s,%s,%s,%s,%s)",(cid_sender,cid_reciver,mid_sender,chat_id,message_type,message_status))
    connection.commit()
    cursor.close()
    connection.close()
