"""Optional export of synthetic appointments to an existing BigQuery dataset."""
import json,os,urllib.request
from google.cloud import bigquery
client=bigquery.Client()
rows=json.load(urllib.request.urlopen(os.getenv('CARE_FLOW_API','http://localhost:3000/api')+'/appointments'))
assert all(r['id'].startswith('DEMO-') for r in rows)
config=bigquery.LoadJobConfig(schema=[bigquery.SchemaField('id','STRING'),bigquery.SchemaField('department','STRING'),bigquery.SchemaField('visit_date','DATE'),bigquery.SchemaField('status','STRING')],write_disposition='WRITE_TRUNCATE')
client.load_table_from_json(rows,os.environ['BIGQUERY_TABLE'],job_config=config).result()
