# API Data Collection and Analysis

## 1. GitHub User API

**Endpoint:** https://api.github.com/users/kabir2216

**HTTP Method:** GET

The GitHub REST API was used to retrieve public profile information.

| Field | Retrieved Value |
|---|---|
| GitHub Username | kabir2216 |
| Public Repositories | 1 |
| Followers | 0 |
| Following | 0 |
| Account Created | 2026-08-25 |

The real name was not publicly provided in the API response.

## 2. JSONPlaceholder Posts API

**Endpoint:** https://jsonplaceholder.typicode.com/posts

**HTTP Method:** GET

The JSONPlaceholder API was used to retrieve all public sample posts.

- HTTP Status: 200 OK
- Number of posts retrieved: 100
- Response format: JSON

### JSON Fields

| Field | Data Type | Description |
|---|---|---|
| userId | Integer | ID of the user |
| id | Integer | Unique post ID |
| title | String | Post title |
| body | String | Post content |

## 3. Python API Script

**File:** fetch_api_data.py

The Python script uses the urllib library to send GET requests to both public APIs.

It:
- Retrieves the GitHub profile.
- Retrieves all 100 JSONPlaceholder posts.
- Saves responses as JSON files.
- Displays HTTP status codes.
- Prints a summary of retrieved information.
- Handles network and HTTP errors.

**Execution command:**

`python3 API/fetch_api_data.py`

## 4. Files Created

- github_profile.json
- posts.json
- sample_posts.json
- fetch_api_data.py
- api_summary.md

## 5. REST API and HTTP Status Codes

A REST API allows different software applications to communicate and exchange data over the internet using HTTP methods such as GET. It commonly sends and receives information in JSON format.

- **200 OK:** The request was successful and the server returned the requested data.
- **404 Not Found:** The requested resource could not be found on the server.

## 6. JSON Extraction Using jq

The following command extracts four fields from the GitHub profile:

`cat API/github_profile.json | jq '{name:.name, repos:.public_repos, followers:.followers, joined:.created_at}'`

- `name`: Retrieves the user's public name.
- `repos`: Retrieves the number of public repositories.
- `followers`: Retrieves the number of followers.
- `joined`: Retrieves the account creation date.

The following command counts the posts:

`cat API/sample_posts.json | jq length`

Output: `100`

## 7. JSON Validation

The following commands were used:

`python3 -m json.tool API/github_profile.json`

`python3 -m json.tool API/sample_posts.json`

Both JSON files passed validation.

## 8. Tools Used

- Python 3
- urllib
- JSON
- jq
- curl
- GitHub REST API
- JSONPlaceholder API

## 9. Conclusion

The API exercise demonstrated how to retrieve information from public REST APIs using HTTP GET requests, process JSON responses, save data into files, extract specific fields, and validate JSON structures using Python.