from llm import ask_gemini
from tools.github_reader import fetch_readme
from tools.repo_search import search_repository

import requests


class CodingResearchAgent:

    MAX_ITERATIONS = 15

    def answer_question(self, repo_url: str, question: str):

        print("Reading README...")
        readme = fetch_readme(repo_url)

        print("Searching repository...")
        files = search_repository(repo_url)

        repo_parts = repo_url.rstrip("/").split("/")
        owner = repo_parts[-2]
        repo = repo_parts[-1]

        relevant_files = []

        keywords = [
            word.strip("?,.!")
            for word in question.lower().split()
            if len(word) > 2
        ]

        for file in files:

            for word in keywords:

                if word in file.lower():
                    relevant_files.append(file)
                    break

            if len(relevant_files) >= 5:
                break

        file_contents = ""

        for file in relevant_files:

            raw_url = f"https://raw.githubusercontent.com/{owner}/{repo}/main/{file}"

            response = requests.get(raw_url)

            if response.status_code != 200:

                raw_url = f"https://raw.githubusercontent.com/{owner}/{repo}/master/{file}"
                response = requests.get(raw_url)

            if response.status_code == 200:

                text = response.text

                if len(text) > 100000:
                    text = text[:100000]

                file_contents += f"\n\n===== {file} =====\n{text}"

        prompt = f"""
You are an expert software engineer.

Repository README:

{readme}

Relevant Files:

{file_contents}

User Question:

{question}

Instructions:

- Answer ONLY using the repository information.
- If the repository does not contain enough information, clearly say so.
- Mention filenames whenever possible.
- Keep the answer professional.
"""

        return ask_gemini(prompt)