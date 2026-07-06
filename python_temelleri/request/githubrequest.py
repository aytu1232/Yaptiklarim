import requests
import os
class GitHub :
    def __init__(self):
        self.api_url = 'https://api.github.com'
        self.token = os.getenv("GITHUB_TOKEN")
    def getUser(self, username):
        response = requests.get(self.api_url+'/users/'+ username)
        return response.json()
    def getRepositories(self,username):
        response = requests.get(self.api_url+'/users/'+ username+'/repos')
        return response.json()
    def createRepository(self, name):

        if not self.token:
            return {"error": "GITHUB_TOKEN bulunamadı"}

        headers = {
            "Authorization": f"token {self.token}",
            "Accept": "application/vnd.github+json"
        }

        response = requests.post(
            self.api_url + "/user/repos",
            headers=headers,
            json={
                "name": name,
                "description": "this is your first repository",
                "homepage": "https://github.com",
                "private": False,
                "has_issues": True,
                "has_projects": True,
                "has_wiki": True
            }
        )

        return response.json()
        
github = GitHub()

while True:
    secim = input("1-kullanıcı\nbul\n2-repo al\n3-repo yarat\n4- cıkış\nsecim:")
    if secim == "4":
        break
    else:
        if secim == "1":
            username = input("kullanıcı ismi: ")
            result = github.getUser(username)
            print(f"name:{result['name']} public repos: {result['public_repos']} followers: {result['followers']}")
        elif secim == "2":
            username = input("kullanıcı ismi: ")
            result = github.getRepositories(username)
            for repo in result:
                print(repo['name'])
        elif secim == "3":
            name = input("repository name:  ")
            result = github.createRepository(name)
            print(result)
            
        else:
            print("yanlış secim.")
