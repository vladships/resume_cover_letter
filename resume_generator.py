"""
Resume Generator
Generates tailored resumes for different roles
"""
from typing import Dict, List, Any
from datetime import datetime


class ResumeGenerator:
    """Generate role-specific resumes"""

    def __init__(self, linkedin_data: Dict, github_data: List[Dict], skills: Dict):
        self.linkedin_data = linkedin_data
        self.github_data = github_data
        self.skills = skills

    def generate_resume(self, role: str, achievements: List[str]) -> Dict[str, Any]:
        """Generate a resume for a specific role"""

        resume = {
            'role': role,
            'personal_info': {
                'name': self.linkedin_data.get('name', 'Your Name'),
                'headline': self._get_role_headline(role),
                'contact': self.linkedin_data.get('contact', {}),
                'linkedin': self.linkedin_data.get('linkedin_url', ''),
                'github': self.linkedin_data.get('github_url', '')
            },
            'summary': self._generate_summary(role),
            'skills': self.skills,
            'experience': self.linkedin_data.get('experience', []),
            'education': self.linkedin_data.get('education', []),
            'projects': self._format_projects(),
            'achievements': achievements,
            'certifications': self.linkedin_data.get('certifications', [])
        }

        return resume

    def _get_role_headline(self, role: str) -> str:
        """Generate role-specific headline"""
        headlines = {
            'BSA': 'Business Systems Analyst | Data-Driven Solutions | Process Optimization',
            'RevOps': 'Revenue Operations Specialist | Sales & Marketing Automation | Analytics',
            'AI Engineer': 'AI/ML Engineer | Deep Learning | Production ML Systems',
            'Data Engineer': 'Data Engineer | Big Data | Cloud Data Platforms | ETL/ELT',
            'Product': 'Product Manager | Data-Driven Product Development | User-Centric Design'
        }
        return headlines.get(role, self.linkedin_data.get('headline', ''))

    def _generate_summary(self, role: str) -> str:
        """Generate role-specific professional summary"""
        base_summary = self.linkedin_data.get('summary', '')

        role_summaries = {
            'BSA': (
                "Results-driven Business Systems Analyst with expertise in translating business "
                "requirements into technical solutions. Proven track record of analyzing complex "
                "business processes, designing data-driven solutions, and facilitating stakeholder "
                "collaboration. Strong technical background combined with business acumen to drive "
                "organizational efficiency and growth."
            ),
            'RevOps': (
                "Strategic Revenue Operations professional specializing in optimizing sales, marketing, "
                "and customer success processes. Expert in implementing automation solutions, analyzing "
                "revenue data, and building scalable operations frameworks. Proven ability to drive "
                "revenue growth through data-driven insights and cross-functional collaboration."
            ),
            'AI Engineer': (
                "Innovative AI/ML Engineer with expertise in developing and deploying production "
                "machine learning systems. Skilled in modern ML frameworks, cloud platforms, and "
                "MLOps practices. Passionate about building scalable AI solutions that deliver "
                "measurable business impact. Strong background in both research and production ML."
            ),
            'Data Engineer': (
                "Experienced Data Engineer specializing in building robust, scalable data pipelines "
                "and infrastructure. Expert in cloud data platforms, ETL/ELT processes, and data "
                "warehouse design. Proven ability to handle large-scale data processing and ensure "
                "data quality and governance. Strong focus on building reliable data systems."
            ),
            'Product': (
                "Data-driven Product Manager with a strong technical background and user-centric "
                "approach. Experienced in leading product development from concept to launch, "
                "conducting user research, and making strategic product decisions. Skilled at "
                "balancing user needs, business objectives, and technical constraints."
            )
        }

        return role_summaries.get(role, base_summary)

    def _format_projects(self) -> List[Dict[str, str]]:
        """Format GitHub projects for resume"""
        projects = []
        for repo in self.github_data:
            if repo.get('name'):
                project = {
                    'name': repo['name'].replace('_', ' ').title(),
                    'description': repo.get('description', 'Software development project'),
                    'technologies': repo.get('technologies', []),
                    'highlights': repo.get('highlights', [])
                }
                projects.append(project)
        return projects

    def format_resume_text(self, resume: Dict[str, Any]) -> str:
        """Format resume as plain text"""
        lines = []

        # Header
        lines.append("=" * 80)
        lines.append(resume['personal_info']['name'].upper())
        lines.append(resume['personal_info']['headline'])
        lines.append("=" * 80)
        lines.append("")

        # Contact Info
        contact = resume['personal_info']['contact']
        if contact:
            lines.append("CONTACT")
            lines.append("-" * 80)
            if contact.get('email'):
                lines.append(f"Email: {contact['email']}")
            if contact.get('phone'):
                lines.append(f"Phone: {contact['phone']}")
            if resume['personal_info'].get('linkedin'):
                lines.append(f"LinkedIn: {resume['personal_info']['linkedin']}")
            if resume['personal_info'].get('github'):
                lines.append(f"GitHub: {resume['personal_info']['github']}")
            lines.append("")

        # Summary
        lines.append("PROFESSIONAL SUMMARY")
        lines.append("-" * 80)
        lines.append(resume['summary'])
        lines.append("")

        # Skills
        if resume['skills']:
            lines.append("TECHNICAL SKILLS")
            lines.append("-" * 80)
            for category, skills in resume['skills'].items():
                if skills:
                    category_name = category.replace('_', ' ').title()
                    lines.append(f"{category_name}: {', '.join(skills)}")
            lines.append("")

        # Experience
        if resume['experience']:
            lines.append("PROFESSIONAL EXPERIENCE")
            lines.append("-" * 80)
            for exp in resume['experience']:
                lines.append(f"{exp.get('title', 'Position')} | {exp.get('company', 'Company')}")
                lines.append(f"{exp.get('start_date', '')} - {exp.get('end_date', 'Present')}")
                if exp.get('description'):
                    lines.append(exp['description'])
                lines.append("")

        # Projects
        if resume['projects']:
            lines.append("PROJECTS")
            lines.append("-" * 80)
            for project in resume['projects']:
                lines.append(f"{project['name']}")
                lines.append(f"Technologies: {', '.join(project.get('technologies', []))}")
                lines.append(project['description'])
                if project.get('highlights'):
                    for highlight in project['highlights']:
                        lines.append(f"  • {highlight}")
                lines.append("")

        # Achievements
        if resume['achievements']:
            lines.append("KEY ACHIEVEMENTS")
            lines.append("-" * 80)
            for achievement in resume['achievements']:
                lines.append(f"• {achievement}")
            lines.append("")

        # Education
        if resume['education']:
            lines.append("EDUCATION")
            lines.append("-" * 80)
            for edu in resume['education']:
                lines.append(f"{edu.get('degree', 'Degree')} | {edu.get('school', 'Institution')}")
                if edu.get('year'):
                    lines.append(f"Graduated: {edu['year']}")
                lines.append("")

        # Certifications
        if resume['certifications']:
            lines.append("CERTIFICATIONS")
            lines.append("-" * 80)
            for cert in resume['certifications']:
                lines.append(f"• {cert}")
            lines.append("")

        return '\n'.join(lines)
