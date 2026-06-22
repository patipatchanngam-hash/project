import pandas as pd

file_path = "C:/xampp/htdocs/project/Project Backend/Excel/ayuttaya.csv"
df = pd.read_csv(file_path, encoding='utf-8')

names = df['name'].astype(str)


def identify_gender(name):
    prefixes_female = ['สมเด็จพระนางเจ้า','พระองค์เจ้าหญิง','พระอรรคชายา','พระองค์เจ้า','พระมเหสี','นางพระยา','เจ้าจอมมารดา','เจ้าฟ้าหญิง','เจ้าฟ้า','พระนาง','กรมพระ','กรมหลวง','เจ้าจอม','เจ้าหญิง','นาง','แม่']
    prefixes_male = ['พระเจ้าบรมวงศ์เธอ พระองค์เจ้า','พระเจ้าบรมวงศ์เธอ กรม','สมเด็จพระ','พระองค์เจ้าชาย','เจ้าฟ้าชาย','สมเด็จ','พระเจ้า','พระยา','เจ้าชาย','ขุน','เจ้า','พระ','พญา']
    
    for prefix in prefixes_female:
        if prefix in name:
            return 'Female'

  
    for prefix in prefixes_male:
        if prefix in name:
            return 'Male'

    return 'Unknown'

df['gender'] = names.apply(identify_gender)

output_file_name = file_path.split('/')[-1][0] + '_gender_output.txt'

with open(output_file_name, 'w', encoding='utf-8') as f:
    for index, row in df.iterrows():
        f.write(f"{row['name']}: {row['gender']}\n")

print(f"Data saved to {output_file_name}")