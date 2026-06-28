import csv
import sys
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin


BASE_URL = "https://volby.cz/pls/ps2017nss/"


def get_soup(url: str) -> BeautifulSoup:
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")


def get_municipalities(soup: BeautifulSoup) -> list:
    municipalities = []

    for row in soup.find_all("tr"):
        cells = row.find_all("td")
        if len(cells) >= 2:
            code = cells[0].text.strip()
            name = cells[1].text.strip()

            link = cells[0].find("a") or cells[1].find("a")
            if link and code.isdigit():
                municipalities.append({
                    "code": code,
                    "location": name,
                    "url": urljoin(BASE_URL, link["href"])
                })

    return municipalities


def get_results(soup: BeautifulSoup):
    registered = envelopes = valid = ""
    results = {}

    tables = soup.find_all("table")

    # najprv zober základné údaje
    for table in tables:
        for row in table.find_all("tr"):
            cells = row.find_all("td")
            if len(cells) >= 5:
                try:
                    reg = cells[3].text.replace("\xa0", "").strip()
                    env = cells[4].text.replace("\xa0", "").strip()
                    val = cells[7].text.replace("\xa0", "").strip()

                    if reg.replace(" ", "").isdigit():
                        registered = reg
                        envelopes = env
                        valid = val
                except:
                    pass

    # potom hlasy strán
    for table in tables:
        for row in table.find_all("tr"):
            cells = row.find_all("td")
            if len(cells) >= 3:
                party = cells[1].text.strip()
                votes = cells[2].text.replace("\xa0", "").strip()

                if party and votes.replace(" ", "").isdigit():
                    results[party] = int(votes)

    return registered, envelopes, valid, results


def save_to_csv(filename: str, data: list):
    all_parties = set()
    for row in data:
        all_parties.update(row["results"].keys())

    headers = ["code", "location", "registered", "envelopes", "valid"] + sorted(all_parties)

    with open(filename, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()

        for row in data:
            line = {
                "code": row["code"],
                "location": row["location"],
                "registered": row["registered"],
                "envelopes": row["envelopes"],
                "valid": row["valid"],
            }
            for party in all_parties:
                line[party] = row["results"].get(party, 0)

            writer.writerow(line)


def main():
    if len(sys.argv) != 3:
        print("Použitie: python main.py <url> <output.csv>")
        sys.exit(1)

    url = sys.argv[1]
    output = sys.argv[2]

    print(f"STAHUJEM DATA: {url}")

    soup = get_soup(url)
    municipalities = get_municipalities(soup)

    all_data = []

    for m in municipalities:
        try:
            m_soup = get_soup(m["url"])
            registered, envelopes, valid, results = get_results(m_soup)

            all_data.append({
                "code": m["code"],
                "location": m["location"],
                "registered": registered,
                "envelopes": envelopes,
                "valid": valid,
                "results": results
            })

        except Exception as e:
            print(f"CHYBA: {m['location']} -> {e}")

    save_to_csv(output, all_data)
    print(f"UKLADAM DO SUBORU: {output}")
    print("HOTOVO")


if __name__ == "__main__":
    main()