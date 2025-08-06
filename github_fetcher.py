import os
import requests
from typing import Dict, List, Optional
from github import Github
import base64
import json

class GitHubFetcher:
    def __init__(self):
        self.github_token = os.getenv("GITHUB_TOKEN")
        if self.github_token:
            self.github = Github(self.github_token)
        else:
            self.github = Github()
    
    def _extract_repo_info(self, url: str) -> tuple:
        """Extract owner and repo name from GitHub URL"""
        # Remove trailing slash and split
        url = url.rstrip('/')
        parts = url.split('/')
        
        if len(parts) >= 5 and parts[2] == 'github.com':
            owner = parts[3]
            repo_name = parts[4]
            return owner, repo_name
        else:
            raise ValueError("Invalid GitHub URL format")
    
    async def fetch_repository(self, repo_url: str) -> Optional[Dict]:
        """
        Fetch repository content from GitHub
        Returns structured data about the repository
        """
        try:
            owner, repo_name = self._extract_repo_info(repo_url)
            
            # Get repository
            repo = self.github.get_repo(f"{owner}/{repo_name}")
            
            # Get repository metadata
            repo_data = {
                "name": repo.name,
                "full_name": repo.full_name,
                "description": repo.description,
                "language": repo.language,
                "stars": repo.stargazers_count,
                "forks": repo.forks_count,
                "created_at": repo.created_at.isoformat(),
                "updated_at": repo.updated_at.isoformat(),
                "topics": repo.get_topics(),
                "files": []
            }
            
            # Get README
            try:
                readme = repo.get_readme()
                repo_data["readme"] = base64.b64decode(readme.content).decode('utf-8')
            except:
                repo_data["readme"] = "No README found"
            
            # Get main files (Java, HTML, CSS, etc.)
            files_to_fetch = [
                "pom.xml", "src/", "*.java", "*.html", "*.css", "*.js",
                "README.md", "*.xml", "*.properties"
            ]
            
            for file_path in files_to_fetch:
                try:
                    if file_path.endswith('/'):
                        # Directory
                        contents = repo.get_contents(file_path)
                        if contents:  # Check if contents is not None
                            for content in contents:
                                if content.type == "file":
                                    file_data = self._get_file_content(content)
                                    if file_data:
                                        repo_data["files"].append(file_data)
                    else:
                        # Specific file or pattern
                        contents = repo.get_contents("")
                        if contents:  # Check if contents is not None
                            for content in contents:
                                if content.name.endswith(file_path.replace('*', '')):
                                    file_data = self._get_file_content(content)
                                    if file_data:
                                        repo_data["files"].append(file_data)
                except Exception as e:
                    print(f"Error fetching {file_path}: {e}")
                    continue
            
            # Get source code from src directory
            try:
                src_contents = repo.get_contents("src")
                if src_contents:  # Check if src_contents is not None
                    for content in src_contents:
                        if content.type == "dir":
                            # Recursively get files from subdirectories
                            self._get_files_recursively(content, repo_data["files"])
                        else:
                            file_data = self._get_file_content(content)
                            if file_data:
                                repo_data["files"].append(file_data)
            except:
                pass
            
            return repo_data
            
        except Exception as e:
            print(f"Error fetching repository: {e}")
            return None
    
    def _get_files_recursively(self, content, files_list):
        """Recursively get files from directories"""
        try:
            contents = content.repository.get_contents(content.path)
            for item in contents:
                if item.type == "dir":
                    self._get_files_recursively(item, files_list)
                else:
                    file_data = self._get_file_content(item)
                    if file_data:
                        files_list.append(file_data)
        except:
            pass
    
    def _get_file_content(self, content) -> Optional[Dict]:
        """Get content of a specific file"""
        try:
            # Skip binary files and large files
            if content.size > 1000000:  # Skip files larger than 1MB
                return None
            
            # Skip binary file types
            binary_extensions = {
                '.gif', '.jpg', '.jpeg', '.png', '.bmp', '.ico', '.svg',
                '.eot', '.ttf', '.woff', '.woff2', '.otf',
                '.pdf', '.zip', '.rar', '.7z', '.tar', '.gz',
                '.exe', '.dll', '.so', '.dylib',
                '.class', '.jar', '.war'
            }
            
            file_extension = os.path.splitext(content.name)[1].lower()
            if file_extension in binary_extensions:
                return None
            
            # Get file content with proper error handling
            try:
                file_content = base64.b64decode(content.content).decode('utf-8')
            except UnicodeDecodeError:
                # If UTF-8 decoding fails, skip this file
                return None
            
            return {
                "name": content.name,
                "path": content.path,
                "size": content.size,
                "type": content.type,
                "content": file_content,
                "sha": content.sha
            }
        except Exception as e:
            print(f"Error getting file content for {content.path}: {e}")
            return None 