import mysql.connector
from Config import config

def create_database() :
    new_config = {key : value for key,value in config.items() if key != "database"}
    connection = mysql.connector.connect(**new_config)
    cursor = connection.cursor()
    cursor.execute("drop database if exists Anonymous_Chat_Bot;")
    cursor.execute("create database if not exists Anonymous_Chat_Bot;")
    connection.commit()
    cursor.close()
    connection.close()
    print("database created successfully.")

def create_table_user() :
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()
    cursor.execute("""
                create table user(
                        cid                     bigint primary key,
                        photo_mid_in_channel    bigint,
                        chat_with_cid           bigint,
                        lat                     DECIMAL(10,8),
                        `long`                  DECIMAL(11,8),
                        name                    varchar(100) not null,
                        last_name               varchar(100),
                        user_name               varchar(100),
                        first_name              varchar(100) not null,
                        age                     TINYINT unsigned not null,
                        city                    varchar(100) not null,
                        gender                  enum("male","female") not null,
                        join_at                 timestamp default current_timestamp,
                        last_update             timestamp default current_timestamp on update current_timestamp
                )
                """)
    connection.commit()
    cursor.close()
    connection.close()
    print("user table created successfully.")
    
def create_table_chat() :
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()
    cursor.execute("""
                create table chat(
                    chat_status             enum("active","block")  default 'active',
                    user1_cid               bigint not null,
                    user2_cid               bigint not null,
                    user_blocker_cid        bigint,
                    user_blocked_cid        bigint,
                    creat_at                timestamp default current_timestamp,
                    foreign key (user1_cid)  references user(cid),
                    foreign key (user2_cid) references user(cid),
                    foreign key (user_blocker_cid)  references user(cid),
                    foreign key (user_blocked_cid) references user(cid),
                    primary key (user1_cid,user2_cid)
                )
                """)
    connection.commit()
    cursor.close()
    connection.close()
    print("chat table created successfully.")
    

def create_table_message() :
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()
    cursor.execute("""
                create table message(
                    cid_sender                  bigint not null ,
                    cid_reciver                 bigint not null , 
                    mid_sender                  INT unsigned not null ,
                    message_status              enum("unsent","sent","deleted","wait_to_edit","edited") default "unsent",
                    message_type                enum("text","photo","audio","voice","video","document","sticker","animation","location","contact") not null default "text",
                    sent_at                     timestamp default current_timestamp,
                    foreign key (cid_sender)    references user(cid),
                    foreign key (cid_reciver)   references user(cid),
                    primary key (cid_sender,mid_sender)
                )
                """)
    connection.commit()
    cursor.close()
    connection.close()
    print("table messgae created successfully . ")

if __name__ == "__main__" :
    create_database()
    create_table_user()
    create_table_chat()
    create_table_message()