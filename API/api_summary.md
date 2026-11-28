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

The real name and other optional profile details were not publicly provided in the API response.

## 2. JSONPlaceholder Posts API

**Endpoint:** https://jsonplaceholder.typicode.com/posts?userId=1

**HTTP Method:** GET

The JSONPlaceholder API was used to retrieve sample posts for user ID 1.

- HTTP Status: 200 OK
- User ID: 1
- Number of posts retrieved: 10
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
- Retrieves JSONPlaceholder posts.
- Saves the responses as JSON files.
- Displays HTTP status codes.
- Prints a summary of the retrieved information.
- Handles network and HTTP errors.

**Execution command:**

`python3 API/fetch_api_data.py`

## 4. Files Created

- github_profile.json
- posts.json
- sample_posts.json
- fetch_api_data.py
- api_summary.md

## 5. Tools Used

- Python 3
- urllib
- JSON
- Python json.tool
- curl
- GitHub REST API
- JSONPlaceholder API

## 6. JSON Validation

The following commands were used:

`python3 -m json.tool API/github_profile.json`

`python3 -m json.tool API/sample_posts.json`

Both JSON files passed validation.

## 7. Conclusion

The API exercise demonstrated how to retrieve information from public REST APIs using HTTP GET requests, process JSON responses, save data into files, and validate JSON structures using Python.
