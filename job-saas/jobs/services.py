import os
import requests

def search_jobs_on_linkedin(
    location: str, 
    keyword: str, 
    country: str, 
    time_range: str = 'Past week', 
    job_type: str, 
    experience_level: str, 
    remote: str, 
    company: str, 
    location_radius: str, 
    limit_per_input: int ='10'
):
    
load_dotenv('job-saas/.env')



headers = {
    "Authorization": f"Bearer {os.getenv('BRIGHTDATA_API_KEY')}",
    "Content-Type": "application/json",
}

data = json.dumps({
    "location": location,
    "keyword": keyword,
    "country": country,
    "time_range": time_range,
    "job_type": job_type,
    "experience_level": experience_level,
    "remote": remote,
    "company": company,
    "location_radius": location_radius,
    "limit_per_input": limit_per_input
})

response = requests.post(
    "https://api.brightdata.com/datasets/v3/scrape?dataset_id=gd_lpfll7v5hcqtkxl6l&notify=false&include_errors=true&type=discover_new&discover_by=keyword",
    headers=headers,
    data=data
)

print(response.json())