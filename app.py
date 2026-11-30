import requests
import streamlit as st

st.set_page_config(
    page_title="GitHub Profile Finder",
    page_icon="🐙",
    layout="wide"
)

st.title("🐙 GitHub Profile Finder")
st.write("Search any GitHub username to explore their profile.")

username = st.text_input("Enter GitHub Username")

if st.button("🔍 Search Profile"):

    if username.strip() == "":
        st.warning("Please enter a username.")

    else:
        url = f"https://api.github.com/users/{username.strip()}"

        try:
            response = requests.get(url, timeout=10)

            if response.status_code == 404:
                st.error("GitHub user not found!")

            else:
                response.raise_for_status()
                user = response.json()

                st.success("Profile found!")

                # Profile section
                col1, col2 = st.columns([1, 3])

                with col1:
                    st.image(user["avatar_url"], width=180)

                with col2:
                    st.header(user.get("name") or user["login"])
                    st.write(f"**Username:** @{user['login']}")
                    st.write(user.get("bio") or "No bio available")
                    st.markdown(
                        f"[View GitHub Profile]({user['html_url']})"
                    )

                # Statistics
                st.divider()

                c1, c2, c3 = st.columns(3)

                c1.metric("Repositories", user["public_repos"])
                c2.metric("Followers", user["followers"])
                c3.metric("Following", user["following"])

                # Repository section
                st.subheader("📚 Latest Repositories")

                repo_url = f"https://api.github.com/users/{username.strip()}/repos"

                repo_response = requests.get(
                    repo_url,
                    params={"sort": "updated", "per_page": 5},
                    timeout=10
                )

                repo_response.raise_for_status()
                repos = repo_response.json()

                for repo in repos:
                    with st.container(border=True):
                        st.markdown(f"### [{repo['name']}]({repo['html_url']})")
                        st.write(
                            repo.get("description")
                            or "No description available"
                        )

                        a, b, c = st.columns(3)

                        a.write(f"💻 {repo.get('language') or 'Unknown'}")
                        b.write(f"⭐ {repo['stargazers_count']}")
                        c.write(f"🍴 {repo['forks_count']}")

        except requests.exceptions.RequestException as e:
            st.error(f"Something went wrong: {e}")