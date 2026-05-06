import requests
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment

API_URL = "https://anapioficeandfire.com/api/characters"

def fetch_all_characters():
    characters = []
    page = 1
    while True:
        response = requests.get(API_URL, params={"page": page, "pageSize": 50})
        response.raise_for_status()
        data = response.json()
        if not data:
            break
        characters.extend(data)
        page += 1
        if page > 43:
            break
    return characters

def count_seasons(character):
    tv_series = character.get("tvSeries", [])
    return len([s for s in tv_series if s.strip()])

def process_characters(raw):
    processed = []
    for char in raw:
        name = char.get("name", "").strip()
        if not name:
            aliases = char.get("aliases", [])
            name = aliases[0] if aliases else "Unknown"

        processed.append({
            "name": name,
            "seasons_count": count_seasons(char),
            "gender": char.get("gender", "Unknown"),
            "culture": char.get("culture", "Unknown"),
            "born": char.get("born", "Unknown"),
            "died": char.get("died", "Unknown"),
            "titles": ", ".join(char.get("titles", [])) or "None",
            "aliases": ", ".join(char.get("aliases", [])) or "None",
            "tv_series": ", ".join([s for s in char.get("tvSeries", []) if s.strip()]) or "None",
            "played_by": ", ".join(char.get("playedBy", [])) or "None",
        })

    return sorted(processed, key=lambda x: x["seasons_count"], reverse=True)

def write_to_excel(characters, filename="characters_output.xlsx"):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Characters"

    header_fill = PatternFill("solid", fgColor="1F4E79")
    header_font = Font(color="FFFFFF", bold=True)

    headers = ["Name", "Seasons Count", "Gender", "Culture",
               "Born", "Died", "Titles", "Aliases", "TV Series", "Played By"]

    for col, header in enumerate(headers, start=1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center")

    for row_idx, char in enumerate(characters, start=2):
        ws.cell(row=row_idx, column=1, value=char["name"])
        ws.cell(row=row_idx, column=2, value=char["seasons_count"])
        ws.cell(row=row_idx, column=3, value=char["gender"])
        ws.cell(row=row_idx, column=4, value=char["culture"])
        ws.cell(row=row_idx, column=5, value=char["born"])
        ws.cell(row=row_idx, column=6, value=char["died"])
        ws.cell(row=row_idx, column=7, value=char["titles"])
        ws.cell(row=row_idx, column=8, value=char["aliases"])
        ws.cell(row=row_idx, column=9, value=char["tv_series"])
        ws.cell(row=row_idx, column=10, value=char["played_by"])

    for col in ws.columns:
        max_len = max(len(str(cell.value or "")) for cell in col)
        ws.column_dimensions[col[0].column_letter].width = min(max_len + 4, 40)

    wb.save(filename)
    return filename

def get_characters_data():
    raw = fetch_all_characters()
    sorted_chars = process_characters(raw)
    filename = write_to_excel(sorted_chars)
    return sorted_chars, filename