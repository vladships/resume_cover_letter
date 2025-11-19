"""
Skills and Achievements Extractor
Combines and categorizes skills from multiple sources
"""
from typing import Dict, List, Set, Any


class SkillsExtractor:
    """Extract and categorize skills for different roles"""

    def __init__(self):
        self.all_skills = set()
        self.categorized_skills = {
            'programming_languages': set(),
            'frameworks': set(),
            'databases': set(),
            'cloud': set(),
            'devops': set(),
            'data_science': set(),
            'business': set(),
            'soft_skills': set()
        }

        # Skill categories mapping
        self.skill_categories = {
            'programming_languages': [
                'Python', 'JavaScript', 'TypeScript', 'Java', 'C++', 'C', 'Go',
                'Rust', 'Ruby', 'PHP', 'Swift', 'Kotlin', 'R', 'SQL', 'Shell/Bash'
            ],
            'frameworks': [
                'React', 'React/TypeScript', 'Vue.js', 'Angular', 'Node.js',
                'Django', 'Flask', 'FastAPI', 'Spring Boot', 'Express.js',
                'Next.js', 'TensorFlow', 'PyTorch', 'scikit-learn', 'Pandas',
                'NumPy', 'Keras'
            ],
            'databases': [
                'PostgreSQL', 'MySQL', 'MongoDB', 'Redis', 'Cassandra',
                'DynamoDB', 'Elasticsearch', 'Neo4j', 'SQL Server', 'Oracle'
            ],
            'cloud': [
                'AWS', 'Azure', 'GCP', 'Google Cloud', 'Cloud Services',
                'Lambda', 'S3', 'EC2', 'Kubernetes', 'EKS', 'ECS'
            ],
            'devops': [
                'Docker', 'Docker Compose', 'Kubernetes', 'CI/CD', 'Jenkins',
                'GitLab CI', 'GitHub Actions', 'Terraform', 'Ansible',
                'YAML/DevOps', 'Make', 'Nginx', 'Apache'
            ],
            'data_science': [
                'Machine Learning', 'Deep Learning', 'Data Analysis',
                'Data Visualization', 'Statistics', 'Jupyter/Python',
                'MLOps', 'Feature Engineering', 'Model Deployment',
                'A/B Testing', 'Predictive Analytics'
            ],
            'business': [
                'Product Management', 'Business Analysis', 'Agile',
                'Scrum', 'Project Management', 'Stakeholder Management',
                'Requirements Gathering', 'Revenue Operations', 'Sales Ops',
                'Marketing Ops', 'CRM', 'Salesforce', 'HubSpot'
            ],
            'soft_skills': [
                'Leadership', 'Communication', 'Problem Solving',
                'Team Collaboration', 'Critical Thinking', 'Strategic Planning',
                'Mentoring', 'Cross-functional Collaboration'
            ]
        }

    def add_skills(self, skills: List[str]):
        """Add skills to the extractor"""
        self.all_skills.update(skills)
        self._categorize_skills()

    def _categorize_skills(self):
        """Categorize skills into different buckets"""
        for skill in self.all_skills:
            categorized = False
            for category, skill_list in self.skill_categories.items():
                if skill in skill_list or any(s.lower() in skill.lower() for s in skill_list):
                    self.categorized_skills[category].add(skill)
                    categorized = True
                    break

            # If not categorized, try to infer from keywords
            if not categorized:
                skill_lower = skill.lower()
                if any(kw in skill_lower for kw in ['python', 'java', 'javascript', 'go', 'rust']):
                    self.categorized_skills['programming_languages'].add(skill)
                elif any(kw in skill_lower for kw in ['docker', 'kubernetes', 'ci', 'cd', 'terraform']):
                    self.categorized_skills['devops'].add(skill)
                elif any(kw in skill_lower for kw in ['aws', 'azure', 'cloud', 'gcp']):
                    self.categorized_skills['cloud'].add(skill)
                elif any(kw in skill_lower for kw in ['database', 'sql', 'nosql', 'postgres', 'mongo']):
                    self.categorized_skills['databases'].add(skill)
                elif any(kw in skill_lower for kw in ['ml', 'ai', 'data science', 'analytics']):
                    self.categorized_skills['data_science'].add(skill)

    def get_skills_for_role(self, role: str) -> Dict[str, List[str]]:
        """Get relevant skills for a specific role"""
        role_mappings = {
            'BSA': ['business', 'databases', 'programming_languages', 'soft_skills'],
            'RevOps': ['business', 'databases', 'programming_languages', 'soft_skills', 'cloud'],
            'AI Engineer': ['programming_languages', 'frameworks', 'data_science', 'cloud', 'devops'],
            'Data Engineer': ['programming_languages', 'databases', 'cloud', 'devops', 'data_science'],
            'Product': ['business', 'soft_skills', 'programming_languages', 'data_science']
        }

        relevant_categories = role_mappings.get(role, [])
        role_skills = {}

        for category in relevant_categories:
            if self.categorized_skills[category]:
                role_skills[category] = sorted(list(self.categorized_skills[category]))

        return role_skills

    def get_all_categorized_skills(self) -> Dict[str, List[str]]:
        """Get all skills organized by category"""
        return {k: sorted(list(v)) for k, v in self.categorized_skills.items() if v}

    def generate_achievements(self, role: str, projects: List[Dict]) -> List[str]:
        """Generate role-specific achievements based on projects and skills"""
        achievements = []

        role_achievement_templates = {
            'BSA': [
                "Analyzed business requirements and translated them into technical specifications",
                "Designed and implemented data-driven solutions to improve business processes",
                "Collaborated with stakeholders to identify and prioritize system improvements",
                "Created comprehensive documentation and process workflows",
                "Facilitated cross-functional team collaboration to deliver projects on time"
            ],
            'RevOps': [
                "Optimized revenue operations processes resulting in improved efficiency",
                "Implemented automation solutions to streamline sales and marketing workflows",
                "Analyzed revenue data to identify growth opportunities and trends",
                "Integrated CRM systems with marketing and sales platforms",
                "Developed dashboards and reports for revenue tracking and forecasting"
            ],
            'AI Engineer': [
                "Developed and deployed machine learning models for production systems",
                "Implemented AI solutions using modern frameworks and cloud platforms",
                "Optimized model performance and reduced inference latency",
                "Built MLOps pipelines for automated model training and deployment",
                "Collaborated with data scientists to productionize research models"
            ],
            'Data Engineer': [
                "Designed and built scalable data pipelines processing large volumes of data",
                "Implemented ETL processes using modern data engineering tools",
                "Optimized database performance and query efficiency",
                "Built data warehouse solutions for analytics and reporting",
                "Ensured data quality and governance across the organization"
            ],
            'Product': [
                "Led product development from ideation through launch",
                "Conducted user research and gathered feedback to inform product decisions",
                "Prioritized product backlog based on business value and user impact",
                "Collaborated with engineering and design teams to deliver features",
                "Defined product metrics and analyzed data to measure success"
            ]
        }

        base_achievements = role_achievement_templates.get(role, [])
        achievements.extend(base_achievements[:5])  # Take top 5

        return achievements
