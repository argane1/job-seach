from dotenv import load_dotenv
import requests
import json
import os

load_dotenv('job-saas/.env')



headers = {
    "Authorization": f"Bearer {os.getenv('BRIGHTDATA_API_KEY')}",
    "Content-Type": "application/json",
}

data = json.dumps({
    "input": [{"location":"paris","keyword":"product manager","country":"FR","time_range":"Past month","job_type":"Full-time","experience_level":"Internship","remote":"On-site","company":"","location_radius":""},{"location":"New York","keyword":"\"python developer\"","experience_level":"Executive","country":"","time_range":"","job_type":"","remote":"","company":"","location_radius":""}],
    "limit_per_input": 10,
})

response = requests.post(
    "https://api.brightdata.com/datasets/v3/scrape?dataset_id=gd_lpfll7v5hcqtkxl6l&notify=false&include_errors=true&type=discover_new&discover_by=keyword",
    headers=headers,
    data=data
)

print(response.json())