import requests
from bs4 import BeautifulSoup

def save_to_txt(filename, link, file_counter, first_heading, data, delimiter=', '):
    with open(filename,'a', encoding='utf-8') as file:
        file.write(f"{file_counter}{delimiter}{first_heading}{delimiter}")
        file.write(delimiter.join(data.split('\n')))
        file.write(f"{delimiter}{link}")
def save_link_only(filename, link, file_counter, delimiter=','):
    with open(filename,'a', encoding='utf-8') as file:
        file.write(f"{file_counter}{delimiter}{link}")

with open('wikipedia_links.txt', 'r') as file:
    links = file.readlines()

file_counter = 1

for link in links:
 
    link = link.strip()
    if link:
       
        response = requests.get(link)
       
        if response.status_code == 200:
        
            html_content = response.content
            soup = BeautifulSoup(html_content, 'html.parser')
            infobox = soup.find('table', class_='infobox')
          
            if infobox:
          
                first_heading = soup.find('h1').text.strip()
                data_to_save = ''
                rows = infobox.find_all('tr')
                for row in rows:
                    header = row.find('th')
                    data = row.find('td')
                    if header and data:
                        data_to_save += f"{header.text.strip()} : {data.text.strip()}\n"

                filename = f"{file_counter}.txt"
                save_to_txt(filename,link,file_counter,first_heading,data_to_save, ',')
                print(f"บันทึกข้อมูลลงในไฟล์ {filename} เรียบร้อยแล้ว")
            else:
                filename = f"{file_counter}.txt"
                save_link_only(filename,link,file_counter, ', ')
                print(f"บันทึกข้อมูลลิงค์ {link} เรียบร้อยแล้ว")     
            file_counter += 1
        else:
            print(f"Failed to fetch {link}. Status code: {response.status_code}")