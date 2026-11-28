
import json
import ssl
import certifi
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
from pathlib import Path

API_DIR = Path(__file__).resolve().parent


def fetch_json(url):
    request = Request(
        url,
        headers={
            "User-Agent": "Beginner-Developer-Ecosystem-Portfolio"
        }
    )

    with urlopen(
        request,
        timeout=20,
        context=ssl.create_default_context(cafile=certifi.where())
    ) as response:
        print(f"HTTP Status: {response.status}")
        return json.loads(response.read().decode("utf-8"))


def save_json(filename, data):
    output_path = API_DIR / filename

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print(f"Saved: {output_path.name}")


def main():
    try:
        print("Fetching GitHub profile...")

        profile = fetch_json(
            "https://api.github.com/users/kabir2216"
        )

        save_json("github_profile.json", profile)

        print("\nFetching JSONPlaceholder posts...")

        posts = fetch_json(
            "https://jsonplaceholder.typicode.com/posts"
        )

        save_json("sample_posts.json", posts)

        print("\nAPI SUMMARY")
        print("GitHub username:", profile.get("login"))
        print("Name:", profile.get("name"))
        print("Public repositories:", profile.get("public_repos"))
        print("Followers:", profile.get("followers"))
        print("Posts retrieved:", len(posts))

        print("\nAPI data retrieval completed successfully.")

    except HTTPError as error:
        print("HTTP error:", error.code, error.reason)

    except URLError as error:
        print("Network error:", error.reason)

    except (TimeoutError, json.JSONDecodeError) as error:
        print("Error:", error)

    except Exception as error:
        print("Unexpected error:", error)


if __name__ == "__main__":
    main()
