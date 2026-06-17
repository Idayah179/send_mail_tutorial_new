from utils import email, modify, read_file,password
from build_html import build_birthday_email
from send import send_birthday_email
import os 

def main():
    content = modify(read_file("data/Birthday_Wish_Template.txt"), "Samiat", "Eniola")
    # print (content)
    html =  build_birthday_email(name="Samiat", body_text=content, sender_name="Eniola")
    #print(html)
    send_birthday_email("harunsamiat@gmail.com", "Happy Birthday, Samiat! 🎉", html, email, password)

main()