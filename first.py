# *args example
def fun(*args):
    return sum(args)

print(fun(5, 10, 15))   

# **kwargs example


def hello(**boyss):
   for g, bay in boyss.items():
      print(g, bay)
hello(a=1, b=2, c=9)      

#texting hello
print("THIS, IS MOYOSORE")
print ("he" ,"is", "a","boy", "end",  sep="...")
print("Today", "is", "Monday", sep="..")
print("i want to be a developer")
print("cyber security is the way")
print("why", "is", "liverpool", "alway", "losing", sep="...")
print("The city where you live is")
print("this boy is't coming'")
# variable
team1 = "Arsenal"
team2 = "Nottingham Forest"
team3 = "Manchester City"
team4 = "Newcastle United"
team5 = "Burnley"
team6 = "Chelsea"
team7 = "Liverpool"
team8 = "Tottenham Hotspur"
score0 = "0"
score1 = "1"
score2 = "2"
score3 = "3"
print(team4, "versus", team3,)
print("Final score:", score2, "to", score1, )
print(team7, "versus", team2)
print("Final score:", score0 ,"to", score3)
print(f"my footbool club is {team7}")
print(team1[0])
print(team1.index("nal"))
print("my football club",  team7)
#integer
a = 70
b =200
c =8
y = 10
x = 25
print(a+b)
print(a**2)
print(type(team1))
print(a/10)
print(y/2)
print('3.0 to the power of 6 =',3.0**6)
print(round(67.8739, 3))
print(len(team1))
#input
hour = 2
num_20 = [2, 5, 8, 14, 17, 20]
boy1 = ["Alameen", "David", "farouk", "ajibola", "moyo", "OLamilekan", "Mojola"]


# Boolean
alameen = False
if alameen:
   print("he is a boy" )
else:
   print("You are Not a Boy")   
if b > a:
    print("b is greater than a")
else:
    print("b is not greater than a")    
print(bool(y))  
age = 16
if age <=20:
    print("age is acceptable")
else:
    print("age is not acceptable")      
boy = 22    
if  boy >= 25:
    print ("chelsea is a small club")
else:
    print("manchester city is shit")        
def welcome():
    print(f"open this file")
print(boy1[2]) 
print("lenght:", len(boy1))
num_20[3] = 11
print(num_20)
print("lenght:", len(num_20))
print(bool(boy1))
t = 25
result = (t > 45)
print(result)
w = 0
com = (w != 0.4)
print(com)
animal = "dog"
abb = (animal < "cat")
print(abb)
if y >= 15:
    print("you are correct")
else:
    print("you are wrong")
if x > 30:
 print("y = x - 10")
else:
 print("y = x + 10")

if (x < 10) and (y > 20):
 print("z = 5")
else:
 print("z = 0")
if hour < 8:
 print("Too early")
elif hour < 12:
 print("Good morning")
elif hour < 13:
 print("Lunchtime")
elif hour < 17:
 print("Good afternoon")
else:
 print("Too late")
print("")
