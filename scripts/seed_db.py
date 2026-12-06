import csv
import sqlite3

conn = sqlite3.connect('data/hr_ops.db')
schema = open('data/schema.sql', 'r').read()
conn.executescript(schema)


with open('data/requisitions.csv', 'r') as f:
    reader = csv.reader(f)
    for i,row in enumerate(reader):  # Adjust the slice as needed
        if i != 0:  # Skip the header row
            conn.execute('INSERT INTO requisitions (req_id,title,department,recruiter,opened_on,status,stage,sla_days) VALUES (?, ?, ?, ?, ?, ?, ?, ?)', row)
                
        
conn.commit()
conn.close()