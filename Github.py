import requests

username = input("Enter your GitHub username: ")
base_url = "https://api.github.com/"

try:
    response = requests.get(f"{base_url}/users/{username}")
    response.raise_for_status()
    user_data = response.json()

    print("\n--- GitHub Profile ---")
    print("Username:", user_data['login'])
    print("Name:", user_data.get('name') or 'N/A')
    print("Bio:", user_data.get('bio') or 'N/A')
    print("Public Repos:", user_data['public_repos'])
    print("Followers:", user_data['followers'])
    print("Following:", user_data['following'])
    print("Profile URL:", user_data['html_url'])
    print("Profile Picture:", user_data['avatar_url'])

except requests.exceptions.RequestException as e:
    print("Error:", e)