from  bs4 import BeautifulSoup as bs
import requests
import csv
url="https://www.scrapethissite.com/pages/simple/"
response=requests.get (url)
#print(response)
soup=bs(response.text)
#type(soup)
#print(soup.find('title').text)
data=soup.find_all('div', class_="col-md-4 country")
#print(data[:2])
#country_1=data[0]
country_list=[]
for country_1 in data:
  country_name=country_1.find('h3',class_="country-name").text.strip()
  #print(country_name)
  country_capital=country_1.find('span',class_="country-capital").text.strip()
  #print(country_capital)
  country_population=country_1.find('span',class_="country-population").text.strip()
  #print(country_population)
  country_area=country_1.find('span',class_="country-area").text.strip()
  #print(country_area)
  country_list.append((country_name,country_capital,country_population,country_area))
print(country_list)
with open("countries.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Country", "Capital", "Population", "Area"])  # header
    writer.writerows(country_list)
print("csv file created successfully!")














