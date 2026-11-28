# API Data Collection and Analysis

## 1. GitHub User API

**API Endpoint:** https://api.github.com/users/kabir2216

The GitHub REST API was used to retrieve public profile information.

| Field | Retrieved Value |
|---|---|
| GitHub Username | kabir2216 |
| Public Repositories | 1 |
| Followers | 0 |
| Following | 0 |
| Public Gists | 0 |
| Account Created | 2026-08-25 |
| Profile URL | https://github.com/kabir2216 |

The real name, location, email and bio were not publicly provided by the API.

## 2. JSONPlaceholder Posts API

**API Endpoint:** https://jsonplaceholder.typicode.com/posts?userId=1

The JSONPlaceholder API was used to retrieve sample post data.

- HTTP Method: GET
- User ID: 1
- Number of posts retrieved: 10
- Response format: JSON
- HTTP Status: 200 OK

### JSON Fields

| Field | Data Type | Description |
|---|---|---|
| userId | Integer | ID of the user |
| id | Integer | Unique post ID |
| title | String | Post title |
| body | String | Post content |

### Sample Record

The first retrieved record contains:

- userId: 1
- id: 1
- title: sunt aut facere repellat provident occaecati excepturi optio reprehenderit

## 3. Tools and Commands Used

- curl -L: Sends HTTP requests and follows redirects.
- Python json.tool: Formats and validates JSON data.
- GitHub REST API: Retrieves public GitHub profile information.
- JSONPlaceholder: Provides sample JSON data for testing.

## 4. Conclusion

The API exercise successfully retrieved public GitHub profile information and sample post data. Both JSON responses were validated using Python's JSON formatting tool.
