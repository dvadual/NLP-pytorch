import requests
from bs4 import BeautifulSoup
import csv
import ast
#from beyond wall
url = 'https://awoiaf.westeros.org/index.php/Category:Characters_by_region'
headers = {"User-Agent":     (  "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/138.0 Safari/537.36"
           ) }
f=csv.writer(open('asoifcharacters.csv','w'))
f.writerow(['Region','Name'])

def pageparsing(url):
    page = requests.get(url,headers=headers)
    soup = BeautifulSoup(page.text,'html.parser')
    character_name_list = soup.find(class_="mw-category-generated")
    if character_name_list == None:
        print(url)
    first_a = character_name_list.find("a")
    character_name_list_items = character_name_list.find_all('a')
    character_list = list(map(lambda x: x.contents[0],character_name_list_items))
    if first_a.contents[0] == "next page":
        character_list=character_list[1:len(character_list)-1]
        next_page ='https://awoiaf.westeros.org'+ first_a.get('href')
        character_list.extend(pageparsing(next_page))
    return character_list
regions=[]
def categoryparse(url):
    global regions
    page = requests.get(url,headers=headers)
    print(page.status_code)
    soup = BeautifulSoup(page.text,'html.parser')
    category_list = soup.find(id="mw-subcategories")
    category_list_items = category_list.find_all(class_ ="CategoryTreeItem")
    for item in category_list_items:
        if "C" in item.find_all('span')[-1].contents[0]:
            category_page = 'https://awoiaf.westeros.org' + item.find('a').get('href')
            if regions and regions[-1][0]== "P":
                regions.pop()
            regions.append(item.find('a').contents[0])
            categoryparse(category_page)
        else:
            if regions and regions[-1][0]== "P":
                regions.pop()
            regions.append("P"+item.find('a').contents[0])
            category_page = 'https://awoiaf.westeros.org' + item.find('a').get('href')
            names = pageparsing(category_page)
            f.writerow([regions,names])
        if url == 'https://awoiaf.westeros.org/index.php/Category:Characters_by_region':
            regions = []



categoryparse(url)

         


        
            




