# Backbeat Books

Andy Yan | Database Design | Assignment 6

Backbeat Books is a music bookstore with 13 titles across four shelves. Readers can browse musicians' biographies, find a beginner's instrument guide, study music theory, or pick out a collection of scores.

## Run the bookstore

Open a terminal in the folder containing the five assignment files. The included database already contains the sample catalog. Start the menu with Python 3:

```bash
python3 bookstore_cli.py
```

Use options 1–4 to browse or search by title and 5–7 to add a book, change its price, or delete it. Option 8 quits. Option 9 searches by author. Try entering `Rev` to find both ukulele guides. Prices are in US dollars, and each image field holds a filename.

## Rebuild the sample database

To restore the original catalog, run the following commands in the same folder using the SQLite command-line shell. The first command replaces the existing bookstore tables, including any changes made through the menu.

```bash
sqlite3 bookstore.db < createTables.sql
sqlite3 bookstore.db < insertRows.sql
```

If the SQLite shell is unavailable, Python 3 can run the same two scripts. From this folder, start `python3` and enter:

```python
import sqlite3
from pathlib import Path

db = sqlite3.connect("bookstore.db")
db.executescript(Path("createTables.sql").read_text())
db.executescript(Path("insertRows.sql").read_text())
db.close()
exit()
```
