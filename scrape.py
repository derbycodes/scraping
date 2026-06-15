import requests
from bs4 import BeautifulSoup
import re
import csv
import os

websites = [
    "https://www.kenol.tech/",
    "https://dodoocodingclub.com/",
    "https://quicktechmega.vercel.app/"
]

phone_pattern = re.compile(
    r'(\+?233[\s\-]?\d{2,3}[\s\-]?\d{3,4}[\s\-]?\d{3,4}|0\d{2,3}[\s\-]?\d{3,4}[\s\-]?\d{3,4})'
)

email_pattern = re.compile(
    r'[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}'
)

location_keywords = [
    # Greater Accra
    "Accra", "Tema", "Madina", "Legon", "Osu",
    "Adabraka", "Labone", "East Legon", "Spintex",
    "Kasoa", "Achimota", "Lapaz", "Dansoman",
    "Kaneshie", "Dome", "Ashaiman", "Teshie",
    "Nungua", "Labadi", "Kanda", "Dzorwulu",
    "Airport", "Cantonments", "Ridge", "Asylum Down",
    "Adenta", "Pantang", "Dodowa", "Prampram",
    "Weija", "Ablekuma", "Mallam", "Gbawe",
    "Darkuman", "Bubuashie", "Awoshie", "Pokuase",
    "Amasaman", "Ofankor", "Nsawam",
    # Ashanti
    "Kumasi", "Obuasi", "Ejisu", "Konongo",
    "Mampong", "Bekwai", "Juaben",
    "Suame", "Adum", "Bantama", "Nhyiaeso",
    "Kwadaso", "Tafo", "Asokwa", "Atonsu",
    "Kaase", "Santasi", "Dichemso",
    # Western
    "Takoradi", "Sekondi", "Tarkwa", "Prestea",
    "Bogoso", "Axim", "Half Assini", "Elubo",
    "Shama", "Komenda",
    # Central
    "Cape Coast", "Elmina", "Winneba", "Swedru",
    "Mankessim", "Saltpond", "Assin Fosu",
    "Dunkwa",
    # Eastern
    "Koforidua", "Nkawkaw", "Suhum", "Akim Oda",
    "Kade", "Asamankese", "Aburi", "Akropong",
    "Somanya", "Mpraeso",
    # Volta
    "Ho", "Hohoe", "Keta", "Aflao", "Denu",
    "Sogakope", "Kpando", "Jasikan",
    # Northern
    "Tamale", "Yendi", "Savelugu", "Gushegu",
    "Salaga", "Bimbilla", "Damongo",
    # Upper East
    "Bolgatanga", "Bawku", "Navrongo", "Zebilla",
    "Sandema", "Bongo", "Paga",
    # Upper West
    "Wa", "Lawra", "Nandom", "Jirapa",
    "Tumu", "Hamile",
    # Brong Ahafo
    "Sunyani", "Techiman", "Berekum",
    "Kintampo", "Atebubu", "Wenchi",
    # Others
    "Ghana"
]

results = []

for url in websites:
    business_name = url
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, "html.parser")
        text = soup.get_text()

        business_name = soup.title.string.strip() if soup.title else business_name
        phones = list(set(phone_pattern.findall(text)))
        emails = list(set(email_pattern.findall(text)))

        # Search for location
        location = "Not found"
        for keyword in location_keywords:
            if keyword.lower() in text.lower():
                location = keyword
                break

        print(f"✅ {business_name} | {phones} | {emails} | {location}")

        results.append({
            "business_name": business_name,
            "website": url,
            "phones": ", ".join(phones),
            "emails": ", ".join(emails),
            "location": location
        })

    except Exception as e:
        print(f"❌ Failed: {url} → {e}")
        results.append({
            "business_name": business_name,
            "website": url,
            "phones": "Error",
            "emails": "Error",
            "location": "Error"
        })

# Save to Desktop
with open(r"C:\Users\Ofori Dee\Desktop\projects\business_contacts.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["business_name", "website", "phones", "emails", "location"])
    writer.writeheader()
    writer.writerows(results)

print("\n✅ Done! Saved to Desktop")
print("📂 File location: C:\\Users\\Ofori Dee\\Desktop\\projects\\business_contacts.csv")