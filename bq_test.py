from google.cloud import bigquery

client = bigquery.Client()

query = "SELECT 1 AS ok"
rows = list(client.query(query).result())
print(rows[0]["ok"])
