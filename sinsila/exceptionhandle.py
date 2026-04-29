import datetime
today=datetime.datetime.now()

try:
   print("Line1")
   print("Line2")
   print("Line3")
   raise Exception("we created a problem in our code")
   print("Line4")
   print("Line5")
   print("Line6")
except Exception as e:
#print("there is an excetion occured")
 fp=open("log.txt","a")
 data="module login"+"Exception Handlefile"+"#"+str(today)+"#"+str(e)
 fp.write(data)
 fp.close()
