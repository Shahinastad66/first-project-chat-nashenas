import telebot
import multiprocessing
import time
from concurrent.futures import ThreadPoolExecutor
from telebot.types import ReplyKeyboardMarkup,ReplyKeyboardRemove, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from Config import config
from DML import *
from DQL import *
from translate import *
import random
from commands import commands
import requests

BOT_Token = "7745849337:AAHgsD2lGSePWMLUTUnt9JShWHBEuJF9TCo"
bot = telebot.TeleBot(BOT_Token)


hide_board = ReplyKeyboardRemove()

channel_cid = -1002894220096
channel_photo_cid = -1002669712767




data = {} 

def listener(messages) :
    for message in messages :
        if message.content_type == "text" :
            print(f"{message.chat.id} {message.chat.first_name} {message.text}")
        else :
            print(f"{message.chat.id} {message.chat.first_name} send {message.content_type} message type .")
bot.set_update_listener(listener)

users_invit_link = {}
def gen_invit_link() :
    while sample_link := random.randint(1,10000000000000) : 
        if sample_link not in users_invit_link.values() :
            return sample_link
        
def is_new_user(cid) :
    if get_user_data(cid) == None : 
        return True
    return True

def user_is_in_chat(cid) :
    try :
        data = get_user_data(cid)
        if data["chat_with_cid"] != None :
            return True
    except :
        return False
    
@bot.message_handler(func = lambda message : user_is_in_chat(message.chat.id))
def send_message_to_other(message) :
    cid = message.chat.id
    mid = message.message_id
    data = get_user_data(cid)
    if data.get("chat_with_cid") != None :
        bot.copy_message(data["chat_with_cid"],cid,mid)
    else :
        default_message_handler(message)

@bot.message_handler(commands=["start"])
def start_command_handler(message) :
    cid = message.chat.id
    if is_new_user(cid) :
        first_name = message.chat.first_name 
        user_last_name = message.chat.last_name    
        bot.copy_message(cid,channel_cid,commands["start"])
        data.setdefault(cid,{})
        data[cid].setdefault("name",None)
        data[cid].setdefault("photo_mid_in_channel",None)
        data[cid].setdefault("age",None)
        data[cid].setdefault("city",None)
        data[cid].setdefault("gender",None)
        data[cid].setdefault("lat",None)
        data[cid].setdefault("long",None)
        if user_last_name == None :
            data[cid].setdefault("last_name",None)
        data[cid].setdefault("last_name",user_last_name)
        data[cid].setdefault("first_name",first_name)
        data[cid].setdefault("user_name",message.from_user.username)
        users_invit_link[cid] = gen_invit_link()
    else :
        bot.copy_message(cid,channel_cid,commands["main_page"],reply_markup=gen_main_keys())

def gen_age_markup() :
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    for age in range(1,100) :
        markup.add(str(age))
    return markup

def is_text(message) :
    if message.content_type == "text" :
        return True
    return False

@bot.message_handler(func= lambda message : data[message.chat.id]["name"] == None)
def get_name_handler(message) :
    cid = message.chat.id
    if is_new_user(cid) :
        name = message.text
        data[cid]["name"] = name
        markup = gen_age_markup()
        bot.copy_message(cid,channel_cid,commands["get_age"],reply_markup=markup)
    else :
        default_message_handler(message)

def gen_get_location_markup() :
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(KeyboardButton(translate["get_location"],request_location=True))
    return markup

@bot.message_handler(func= lambda message : data[message.chat.id]["age"] == None)
def get_age_handler(message) :
    cid = message.chat.id
    age = message.text
    try :
        int(age)
        data[cid]["age"] = age
        bot.copy_message(cid,channel_cid,commands["get_city"],reply_markup=gen_get_location_markup())
    except :
        default_message_handler(message)

def latlone_to_city(lat,long) :
    url = f"https://nominatim.openstreetmap.org/reverse?format=json&lat={lat}&lon={long}"
    headers = {
        "User-Agent" : "my-app-name"       
    }
    res = requests.get(url, headers=headers)
    data = res.json()
    city = data["address"]["city"]
    return city

def gen_gender_markup() :
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(translate["male"],callback_data="gender_male"),InlineKeyboardButton(translate["female"],callback_data="gender_female"))
    return markup

@bot.message_handler(content_types=["location"])
def get_gender_handler(message) :
    cid = message.chat.id
    if data[cid]["city"] == None and data[cid]["age"] != None :
        user_message = bot.copy_message(cid,channel_cid,commands["loc_saved"],reply_markup=hide_board)
        bot.delete_message(cid,user_message.message_id)
        lat = message.location.latitude
        long = message.location.longitude
        data[cid]["lat"] = lat
        data[cid]["long"] = long
        city = latlone_to_city(lat,long)
        data[cid]["city"] = city
        bot.copy_message(cid,channel_cid,commands["get_gender"],reply_markup=gen_gender_markup())
    else :
        default_message_handler(message)

def gen_profile_caption(cid) :
    name = data[cid]["name"]
    age = data[cid]["age"]
    city = data[cid]["city"]
    gender = data[cid]["gender"]
    caption = f"{translate["name"]} : {name}\n{translate["age"]} : {age}\n{translate["city"]} : {city}\n{translate["gender"]} : {translate[gender]}"
    return caption

def gen_profile_markup() :
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(translate["change_info"],callback_data="change_info"),InlineKeyboardButton(translate["change_photo"],callback_data="change_photo"))
    return markup

@bot.callback_query_handler(func=lambda call : call.data.startswith("gender"))
def get_city_handler(call) :
    cid = call.message.chat.id
    call_id = call.id
    data = call.data
    mid = call.message.message_id
    if data[cid]["gender"] == None :
        gender = data.split("_")[-1]
        data[cid]["gender"] = gender
        bot.copy_message(cid,channel_cid,commands["end_of_getting_info"])
        bot.answer_callback_query(call_id,translate["end_of_getting_info_callback_answer"])
        gender = data[cid]["gender"]
        user = data[cid]
        add_user(cid,user["name"],user["first_name"],user["lat"],user["long"],user["age"],user["city"],user["gender"],user["last_name"],user["user_name"],user["photo_mid_in_channel"])
        markup = gen_profile_markup()
        markup.add(InlineKeyboardButton(translate["start_find_people"],callback_data="show_main_keys"))
        if gender == "female" :
            bot.copy_message(cid,channel_cid,commands["female_profile_picture"],caption=gen_profile_caption(cid),reply_markup=markup)
        else :
            bot.copy_message(cid,channel_cid,commands["male_profile_picture"],caption=gen_profile_caption(cid),reply_markup=markup)
    else :
        bot.answer_callback_query(call_id,translate["invalid_message"])

get_photo_step = {} 


@bot.callback_query_handler(func=lambda call : call.data.startswith("change"))
def change_profile_photo(call) :
    call_id = call.id
    data = call.data
    mid = call.message.message_id
    cid = call.message.chat.id
    req = data.split("_")[-1]
    if req == "photo" :
        bot.copy_message(cid,channel_cid,commands["change_user_photo"])
        bot.answer_callback_query(call_id,translate["req_picture_call_ans"])
        get_photo_step[cid] = "on"


@bot.message_handler(content_types=["photo"])
def photo_handler(message) :
    cid = message.chat.id
    mid = message.message_id
    if get_photo_step.get(cid) :
        photo_message = bot.copy_message(channel_photo_cid,cid,mid)
        photo_mid_in_channel_photo = photo_message.message_id
        change_photo(photo_mid_in_channel_photo,cid)
        get_photo_step.pop(cid)
        bot.copy_message(cid,channel_cid,commands["profile_photo_changed"],reply_markup=gen_main_keys())
        get_profile(cid)
    else :
        default_message_handler(message)


def gen_main_keys() :
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(translate["search"])
    markup.add(translate["profile"])
    return markup

def main_page(message) :
    cid = message.chat.id
    markup = gen_main_keys()
    bot.copy_message(cid,channel_cid,commands["main_page"],reply_markup=markup)
    
def get_profile(cid,cid_reciver = None) :
    if cid_reciver == None :
        cid_reciver = cid
    markup = gen_profile_markup()
    data = get_user_data(cid)
    gender = data["gender"]
    if data.get("photo_mid_in_channel") != None : 
        bot.copy_message(cid_reciver,channel_photo_cid,data["photo_mid_in_channel"],caption=gen_profile_caption(cid),reply_markup=markup)
    else :   
        if gender == "female" :
            bot.copy_message(cid_reciver,channel_cid,commands["female_profile_picture"],caption=gen_profile_caption(cid),reply_markup=markup)
        else :
            bot.copy_message(cid_reciver,channel_cid,commands["male_profile_picture"],caption=gen_profile_caption(cid),reply_markup=markup)

@bot.callback_query_handler(func = lambda call : call.data.startswith("show"))
def show_main_keys(call) :
    call_id = call.id
    data = call.data
    cid = call.message.chat.id
    mid = call.message.message_id
    bot.copy_message(cid,channel_cid,commands["main_page"],reply_markup=gen_main_keys())
    bot.answer_callback_query(call_id)

@bot.message_handler(func = lambda message : message.text == translate["profile"])
def profile_key_handler(message) :
    cid = message.chat.id
    get_profile(cid)

def gen_search_markup() :
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(translate["female"],callback_data="search_girl"),InlineKeyboardButton(translate["male"],callback_data="search_boy"))
    markup.add(InlineKeyboardButton(translate["random"],callback_data="search_random"))
    markup.add(InlineKeyboardButton(translate["same_age"],callback_data="search_age"),InlineKeyboardButton(translate["near_location"],callback_data="search_location"))
    return markup

@bot.message_handler(func = lambda message : message.text == translate["search"])
def serch_key_handler(message) :
    cid = message.chat.id
    data = get_user_data(cid)
    if data["chat_with_cid"] == None :
        bot.copy_message(cid,channel_cid,commands["get_search_status"],reply_markup=gen_search_markup())
    else :
        exit_from_chat_reply = InlineKeyboardMarkup()
        exit_from_chat_reply.add(InlineKeyboardButton(translate["exit"],callback_data="press_exit"))
        bot.copy_message(cid,channel_cid,commands["close_the_chat"])

def gen_send_user_markup(cid_sender,cid_reciver) :
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(translate["yes"],callback_data=f"user_{cid_reciver}_accept_{cid_sender}"),InlineKeyboardButton(translate["no"],callback_data="user_{cid_reciver}_reject_{cid_sender}"))
    return markup 


    
@bot.callback_query_handler(func= lambda call : call.data.startswith("search"))
def search_callback_handler(call) :
    cid = call.message.chat.id
    mid = call.message.message_id
    call_id = call.id
    call_data = call.data
    search_status = call_data.split("_")[-1]
    if search_status == "random" :
        bot.answer_callback_query(call_id,translate["wait_please"])
        all_data = get_all_user_data()
        while True :
            user_no = random.randint(0,len(all_data)-1)
            if all_data[user_no].get("chat_with_cid") == None and  all_data[user_no].get("cid") != cid :
                data = get_user_data(cid)
                user2 = all_data[user_no]
                data["chat_with_cid"] = user2["cid"]
                main_user_data = get_user_data(cid)
                bot.copy_message(cid,channel_cid,commands["please_wait"])
                main_user_gender = main_user_data["gender"]
                gender = main_user_gender
                markup = gen_send_user_markup(cid,user2["cid"])
                if main_user_data.get("photo_mid_in_channel") != None : 
                    bot.copy_message(user2["cid"],channel_photo_cid,data["photo_mid_in_channel"],caption=gen_profile_caption(cid),reply_markup=markup)
                else :   
                    if gender == "female" :
                        bot.copy_message(user2["cid"],channel_cid,commands["female_profile_picture"],caption=gen_profile_caption(cid),reply_markup=markup)
                    else :
                        bot.copy_message(user2["cid"],channel_cid,commands["male_profile_picture"],caption=gen_profile_caption(cid),reply_markup=markup)
                break

@bot.callback_query_handler(func=lambda call : call.data.startswith("user"))
def request_user_handler(call) :
    call_id = call.id
    mid = call.message.message_id
    cid = call.message.chat.id
    data = call.data
    status = data.split("_")[2]
    user_sender = data.split("_")[-1]
    user_reciver = data.split("_")[1]
    if status == "accept" :
        add_chat(user_sender,user_reciver)
        change_chat(user_sender,user_reciver)
        change_chat(user_reciver,user_sender)
        user_sender_data = get_user_data(cid)
        user_sender_gender = user_sender_data["gender"]
        gender = user_sender_gender
        if user_sender_data.get("photo_mid_in_channel") != None : 
            bot.copy_message(int(user_sender),channel_photo_cid,data["photo_mid_in_channel"],caption=gen_profile_caption(int(user_reciver)))
        else :   
            if gender == "female" :
                bot.copy_message(int(user_sender),channel_cid,commands["female_profile_picture"],caption=gen_profile_caption(int(user_reciver)))
            else :
                bot.copy_message(int(user_sender),channel_cid,commands["male_profile_picture"],caption=gen_profile_caption(int(user_reciver)))
        bot.copy_message(user_sender,channel_cid,commands["start_chat"])
        bot.copy_message(user_reciver,channel_cid,commands["start_chat"])
    #elif status == "reject" :



@bot.callback_query_handler(func=lambda call : call.data.startswith("press"))
def new_chat_when_user_is_in_the_chat(call) :
    call_id = call.id
    data = call.data
    mid = call.message.message_id
    cid = call.message.chat.id
    if get_user_data(cid)["chat_with_cid"] != None :
        if data.split("_")[-1] == "exit" :
            change_chat(cid)
            bot.copy_message(cid,channel_cid,commands["exit_from_chat"])
            
@bot.message_handler(func=lambda message : True)
def default_message_handler(message) :
    cid = message.chat.id
    mid = message.message_id
    bot.copy_message(cid,channel_cid,commands["invalid_message"],reply_to_message_id=mid)



bot.infinity_polling()