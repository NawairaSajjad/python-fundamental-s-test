import requests;
from playsound import playsound
from rembg import remove
from PIL import Image

# What is a variable in Python? Write an example with name and age.
# variable is the container that can store your data of different types. In python variables are type annotated .

name = "Nawaira Sajjad"
year = 2025
pi = 3.14
eitherCodingingFun = True 

# If a = 10 and b = 3, find the result of a+b, a-b, a*b, a/b, a%b.

a = 10
b = 3
print(a+b)
print(a-b)
print(a*b)
print(round(a/b,2))
print(a%b)

#  Write a program that checks if a number is Even or Odd.

userChoice = int(input("enter the number: "))
if userChoice % 2 == 0 :
    print("Number is even")
else:
    print("Number is odd")
    
 # Write a program that takes marks and prints grade (A, B, C, Fail).

eng = int(input('enter your english score: '))
urdu = int(input('enter your urdu score: '))
chemistry =  int(input('enter your chemistry score: '))

ObtainedMarks = eng+urdu+chemistry

print('Total Marks : ',ObtainedMarks)
percentage = ObtainedMarks/300 *100

if percentage >= 90 :
    print("A grade",percentage)
elif percentage  >=80 or percentage <=90 :
    print("A- grade",percentage) 
elif percentage  >=70 or percentage <=80 :
    print("B grade",percentage) 
elif percentage  >=60 or percentage <=70 :
    print("C grade",percentage) 
else :
    print("you have to try again !!")
    
# Use a for loop to print even numbers between 1 and 20
for i in range(1,20):
    if i % 2 == 0 :
        print(i)
# Use a while loop to print numbers from 10 down to 1.
i = 11
while(i > 1) :
    i-=1
    print(i)
    
# Which package is used for API requests? Write code to fetch Surah 1 name.
# in python  request package is used for Api request.


response = requests.get("http://api.alquran.cloud/v1/surah")
if response.status_code == 200 :
     surah = response.json()["data"]
     for i in surah :
         if i["number"] == 1 :
             print(i["englishName"])
# What is rembg used for? Write code to remove the background of "photo.png".
# rembg is used for remove the background of an image


# Write code to play "surah.mp3" using playsound.
listen = input('\n\n Do you want to listen the recitation of last two ayah of Surah al-Baqarah : ')
if listen == 'yes':
 playsound("audio/lastTwo.mp3")

# Integration Task: Ask the user for a Surah number, fetch its name from the API, print it, and then play "surah.mp3".
response = requests.get('https://hadithapi.com/api/sahih-bukhari/chapters?apiKey=$2y$10$wFpzPIsfUZ3phbHdd50jKeiw4FrlG6dex6WCBUKetECwTY7C6bi')
if response.status_code == 200 :
    chalptersList = response.json()["chapters"]
    userChoice = input("Which chapter you want to read : ")
    for i in chalptersList :
     if i["chapterNumber"] == userChoice :
      print(i["chapterEnglish"],' -',i["bookSlug"])