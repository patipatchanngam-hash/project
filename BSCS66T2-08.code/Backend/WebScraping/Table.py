import requests
from bs4 import BeautifulSoup

url = 'https://th.wikipedia.org/wiki/%E0%B8%9E%E0%B8%A3%E0%B8%B0%E0%B8%9A%E0%B8%B2%E0%B8%97%E0%B8%AA%E0%B8%A1%E0%B9%80%E0%B8%94%E0%B9%87%E0%B8%88%E0%B8%9E%E0%B8%A3%E0%B8%B0%E0%B8%A1%E0%B8%AB%E0%B8%B2%E0%B8%A0%E0%B8%B9%E0%B8%A1%E0%B8%B4%E0%B8%9E%E0%B8%A5%E0%B8%AD%E0%B8%94%E0%B8%B8%E0%B8%A5%E0%B8%A2%E0%B9%80%E0%B8%94%E0%B8%8A%E0%B8%A1%E0%B8%AB%E0%B8%B2%E0%B8%A3%E0%B8%B2%E0%B8%8A_%E0%B8%9A%E0%B8%A3%E0%B8%A1%E0%B8%99%E0%B8%B2%E0%B8%96%E0%B8%9A%E0%B8%9E%E0%B8%B4%E0%B8%95%E0%B8%A3#%E0%B8%9E%E0%B8%A3%E0%B8%B0%E0%B8%A3%E0%B8%B2%E0%B8%8A%E0%B8%AA%E0%B8%B1%E0%B8%99%E0%B8%95%E0%B8%95%E0%B8%B4%E0%B8%A7%E0%B8%87%E0%B8%A8%E0%B9%8C'
response = requests.get(url)


if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')
    
    table = soup.find('table', class_='toccolours')

    if not table:
        table = soup.find('table', class_='wikitable')
    
    if table:
        links = []
        for row in table.find_all('tr'):
            for link in row.find_all('a', href=True):
                href = link['href']
            
                if not href.endswith('.svg') and not href.endswith('.jpg') and 'cite_note' not in href:
               
                    if href.startswith('/'):
                        href = f'https://th.wikipedia.org{href}'
                    links.append(href)
    
        with open('wikipedia_links.txt', 'w', encoding='utf-8') as file:
            for link in links:
                file.write(f'{link}\n')
    else:
        print("์No table Found")
else:
    print(f"Failed to recive respond")