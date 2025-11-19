"""
GitHub Repository Scanner
Scans local Git repositories and extracts project information
"""
import os
import json
import subprocess
from typing import Dict, List, Any
from pathlib import Path


class GitHubScanner:
    """Scan and analyze GitHub repositories"""

    def __init__(self, workspace_path: str = None):
        self.workspace_path = workspace_path or os.getcwd()
        self.repos_data = []

    def scan_local_repo(self, repo_path: str = None) -> Dict[str, Any]:
        """Scan a local Git repository"""
        if repo_path is None:
            repo_path = self.workspace_path

        repo_info = {
            'name': '',
            'description': '',
            'languages': [],
            'topics': [],
            'readme_content': '',
            'technologies': set(),
            'files': []
        }

        try:
            # Get repository name
            remote_url = subprocess.run(
                ['git', 'remote', 'get-url', 'origin'],
                cwd=repo_path,
                capture_output=True,
                text=True
            )
            if remote_url.returncode == 0:
                url = remote_url.stdout.strip()
                repo_info['name'] = url.split('/')[-1].replace('.git', '')

            # Scan for files and detect technologies
            for root, dirs, files in os.walk(repo_path):
                # Skip .git directory
                if '.git' in root:
                    continue

                for file in files:
                    file_path = os.path.join(root, file)
                    repo_info['files'].append(file)

                    # Detect technologies from file extensions
                    ext = os.path.splitext(file)[1]
                    tech_mapping = {
                        '.py': 'Python',
                        '.js': 'JavaScript',
                        '.ts': 'TypeScript',
                        '.jsx': 'React',
                        '.tsx': 'React/TypeScript',
                        '.java': 'Java',
                        '.go': 'Go',
                        '.rs': 'Rust',
                        '.cpp': 'C++',
                        '.c': 'C',
                        '.rb': 'Ruby',
                        '.php': 'PHP',
                        '.swift': 'Swift',
                        '.kt': 'Kotlin',
                        '.sql': 'SQL',
                        '.sh': 'Shell/Bash',
                        '.yml': 'YAML/DevOps',
                        '.yaml': 'YAML/DevOps',
                        '.json': 'JSON',
                        '.xml': 'XML',
                        '.html': 'HTML',
                        '.css': 'CSS',
                        '.scss': 'SCSS',
                        '.vue': 'Vue.js',
                        '.r': 'R',
                        '.ipynb': 'Jupyter/Python',
                        '.tf': 'Terraform',
                        '.docker': 'Docker',
                    }

                    if ext in tech_mapping:
                        repo_info['technologies'].add(tech_mapping[ext])

                    # Check for specific files that indicate technologies
                    if file == 'requirements.txt':
                        repo_info['technologies'].add('Python')
                    elif file == 'package.json':
                        repo_info['technologies'].add('Node.js')
                    elif file == 'Dockerfile':
                        repo_info['technologies'].add('Docker')
                    elif file == 'docker-compose.yml':
                        repo_info['technologies'].add('Docker Compose')
                    elif file == 'Makefile':
                        repo_info['technologies'].add('Make')
                    elif file == 'pom.xml':
                        repo_info['technologies'].add('Maven/Java')
                    elif file == 'build.gradle':
                        repo_info['technologies'].add('Gradle/Java')
                    elif file == 'Cargo.toml':
                        repo_info['technologies'].add('Rust/Cargo')
                    elif file == 'go.mod':
                        repo_info['technologies'].add('Go Modules')

            # Read README if exists
            readme_files = ['README.md', 'README.txt', 'README', 'readme.md']
            for readme in readme_files:
                readme_path = os.path.join(repo_path, readme)
                if os.path.exists(readme_path):
                    try:
                        with open(readme_path, 'r', encoding='utf-8') as f:
                            repo_info['readme_content'] = f.read()
                            # Extract description from first paragraph
                            lines = repo_info['readme_content'].split('\n')
                            for line in lines:
                                if line.strip() and not line.startswith('#'):
                                    repo_info['description'] = line.strip()
                                    break
                        break
                    except Exception as e:
                        print(f"Error reading README: {e}")

            repo_info['technologies'] = sorted(list(repo_info['technologies']))

        except Exception as e:
            print(f"Error scanning repository: {e}")

        return repo_info

    def analyze_repos(self) -> List[Dict[str, Any]]:
        """Analyze all repositories in workspace"""
        repo_data = self.scan_local_repo()
        self.repos_data.append(repo_data)
        return self.repos_data

    def extract_skills(self) -> List[str]:
        """Extract technical skills from all repos"""
        skills = set()
        for repo in self.repos_data:
            skills.update(repo.get('technologies', []))
        return sorted(list(skills))

    def save_analysis(self, output_path: str):
        """Save repository analysis to JSON"""
        with open(output_path, 'w') as f:
            json.dump(self.repos_data, f, indent=2)

    def generate_project_descriptions(self) -> List[Dict[str, str]]:
        """Generate project descriptions from repo data"""
        projects = []
        for repo in self.repos_data:
            project = {
                'name': repo['name'],
                'description': repo.get('description', 'Project repository'),
                'technologies': ', '.join(repo.get('technologies', [])),
                'highlights': []
            }
            projects.append(project)
        return projects
