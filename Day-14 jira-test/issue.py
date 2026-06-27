import requests
from requests.auth import HTTPBasicAuth

JIRA_URL = ""
EMAIL = ""
API_TOKEN = ''

auth = HTTPBasicAuth(EMAIL, API_TOKEN)

headers = {
    "Accept": "application/json"
}

# Get all projects
response = requests.get(
    f"{JIRA_URL}/rest/api/3/project",
    headers=headers,
    auth=auth
)

projects = response.json()

for project in projects:
    print("\n" + "=" * 50)
    print(f"Project Name : {project['name']}")
    print(f"Project Key  : {project['key']}")
    print("=" * 50)

    # Get details of the project
    project_response = requests.get(
        f"{JIRA_URL}/rest/api/3/project/{project['key']}",
        headers=headers,
        auth=auth
    )

    project_data = project_response.json()

    if "issueTypes" in project_data:
        print("Issue Types:")
        for issuetype in project_data["issueTypes"]:
            print(f"  {issuetype['name']} -> {issuetype['id']}")
    else:
        print("No issueTypes found.")
        print(project_data)