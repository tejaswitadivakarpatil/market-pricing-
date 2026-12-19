"""Run the SQL analyses using the bundled CSVs and Python's standard library.
Usage: python run_analysis.py [project_folder]
"""
import csv, json, sqlite3, sys
from pathlib import Path
base = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
schema = json.loads((base / 'schema.json').read_text(encoding='utf-8'))
con = sqlite3.connect(':memory:')
for table, columns in schema.items():
    con.execute('CREATE TABLE '+table+' ('+', '.join(name+' '+kind for name,kind in columns)+')')
    with (base / (table+'.csv')).open(encoding='utf-8',newline='') as f:
        reader=csv.reader(f)
        assert next(reader)==[name for name,kind in columns]
        con.executemany('INSERT INTO '+table+' VALUES ('+','.join('?' for _ in columns)+')',reader)
print('Project:', base.name)
for section in (base/'analysis.sql').read_text(encoding='utf-8').split(';'):
    if not section.strip(): continue
    cur=con.execute(section)
    if cur.description:
        headers=[c[0] for c in cur.description]
        rows=cur.fetchall()
        print('\n'+section.strip().splitlines()[0].removeprefix('-- '))
        print(' | '.join(headers))
        for row in rows[:20]: print(' | '.join(str(x) for x in row))
        if len(rows)>20: print(f'... {len(rows)-20} more rows. Export full results in a SQL editor.')
con.close()
