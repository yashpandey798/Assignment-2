cat > /mnt/user-data/outputs/README.md << 'EOF'
# Q1 - Houses of Ice and Fire

## What does it do?

Fetches all houses and regions from the Ice and Fire API,
sorts them alphabetically, and saves the output to a text file.

---

## Tech Stack

| Layer | Technology |
| --- | --- |
| Language | Python 3.10+ |
| Framework | FastAPI |
| Validation | Pydantic |
| Server | Uvicorn |
| HTTP Client | Requests |
| Data Source | anapioficeandfire.com |

---

## Folder Structure

```
q1_houses/
├── main.py                    ← App entry point
├── requirements.txt           ← Dependencies
├── schemas/
│   └── houses.py              ← API response format (Pydantic)
├── services/
│   └── houses_service.py      ← Business logic (fetch, sort, write file)
└── routers/
    └── houses.py              ← API endpoint
```

---

## Solution Explained

- Calls `https://anapioficeandfire.com/api/houses` with pagination
- Extracts `name` and `region` from each house
- Sorts all houses alphabetically by name
- Saves output to `houses_output.txt`
- Returns sorted list as JSON response

---

## Step-by-Step Setup

### Step 1: Install Dependencies

```
pip install -r requirements.txt
```

### Step 2: Run Server

```
python -m uvicorn main:app --reload
```

### Step 3: Open Swagger UI

```
http://127.0.0.1:8000/docs
```

---

## Test API

### Endpoint

```
GET /api/getHouses
```

---

## Output Screenshots

![Q1 Output 1](Screenshots/ass2_q1_output_1.png)
![Q1 Output 2](Screenshots/ass2_q1_output_2.png)

---

# Q2 - Books of Ice and Fire

## What does it do?

Reads all books from the Ice and Fire API, builds a dictionary of
book details, and saves the output to a CSV file.

---

## Tech Stack

| Layer | Technology |
| --- | --- |
| Language | Python 3.10+ |
| Framework | FastAPI |
| Validation | Pydantic |
| Server | Uvicorn |
| HTTP Client | Requests |
| File Output | CSV (built-in) |
| Data Source | anapioficeandfire.com |

---

## Folder Structure

```
q2_books/
├── main.py                    ← App entry point
├── requirements.txt           ← Dependencies
├── schemas/
│   └── books.py               ← API response format (Pydantic)
├── services/
│   └── books_service.py       ← Business logic (fetch, build dict, write CSV)
└── routers/
    └── books.py               ← API endpoint
```

---

## Solution Explained

- Calls `https://anapioficeandfire.com/api/books`
- Builds dictionary: `{book_name: [pages, date_of_release, ISBN, publisher]}`
- Saves dictionary to `books_output.csv`
- Returns book list as JSON response

---

## Step-by-Step Setup

### Step 1: Install Dependencies

```
pip install -r requirements.txt
```

### Step 2: Run Server

```
python -m uvicorn main:app --reload
```

### Step 3: Open Swagger UI

```
http://127.0.0.1:8000/docs
```

---

## Test API

### Endpoint

```
GET /api/getBooks
```

---

## Output Screenshots

![Q2 Output 1](Screenshots/ass2_q2_output_1.png)
![Q2 Output 2](Screenshots/ass2_q2_out_2.png)

---

# Q3 - Characters of Ice and Fire

## What does it do?

Fetches all characters from the Ice and Fire API, counts how many
TV seasons each character appeared in, sorts by season count,
and saves all data to an Excel file.

---

## Tech Stack

| Layer | Technology |
| --- | --- |
| Language | Python 3.10+ |
| Framework | FastAPI |
| Validation | Pydantic |
| Server | Uvicorn |
| HTTP Client | Requests |
| File Output | Excel (openpyxl) |
| Data Source | anapioficeandfire.com |

---

## Folder Structure

```
q3_characters/
├── main.py                      ← App entry point
├── requirements.txt             ← Dependencies
├── schemas/
│   └── characters.py            ← API response format (Pydantic)
├── services/
│   └── characters_service.py    ← Business logic (fetch, count, sort, Excel)
└── routers/
    └── characters.py            ← API endpoint
```

---

## Solution Explained

- Calls `https://anapioficeandfire.com/api/characters` with pagination
- For each character counts how many TV seasons they appeared in
- Sorts characters by season count (descending)
- Saves all data to `characters_output.xlsx` with formatted headers
- Returns top 50 characters as JSON response

---

## Step-by-Step Setup

### Step 1: Install Dependencies

```
pip install -r requirements.txt
```

### Step 2: Run Server

```
python -m uvicorn main:app --reload
```

### Step 3: Open Swagger UI

```
http://127.0.0.1:8000/docs
```

---

## Test API

### Endpoint

```
GET /api/getCharacters
```

---

## Output Screenshots

![Q3 Output 1](Screenshots/ass2_q3_output_1.png)
![Q3 Output 2](Screenshots/ass2_q3_output_2.png)
EOF
echo "Done"
Output

Done