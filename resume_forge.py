#!/usr/bin/env python3
"""
Resume Forge - Main Orchestrator
Generates tailored resumes and cover letters for multiple roles
"""
import os
import json
import sys
from pathlib import Path

from linkedin_parser import LinkedInParser
from github_scanner import GitHubScanner
from skills_extractor import SkillsExtractor
from resume_generator import ResumeGenerator
from cover_letter_generator import CoverLetterGenerator
from document_generator import DocumentGenerator


class ResumeForge:
    """Main orchestrator for Resume Forge system"""

    def __init__(self, workspace_path: str = None):
        self.workspace_path = workspace_path or os.getcwd()
        self.output_dir = os.path.join(self.workspace_path, 'resume_forge')
        self.data_dir = os.path.join(self.output_dir, 'data')
        self.resumes_dir = os.path.join(self.output_dir, 'resumes')
        self.cover_letters_dir = os.path.join(self.output_dir, 'cover_letters')

        # Create directories
        os.makedirs(self.data_dir, exist_ok=True)
        os.makedirs(self.resumes_dir, exist_ok=True)
        os.makedirs(self.cover_letters_dir, exist_ok=True)

        # Initialize components
        self.linkedin_parser = LinkedInParser()
        self.github_scanner = GitHubScanner(workspace_path)
        self.skills_extractor = SkillsExtractor()

        # Target roles
        self.roles = ['BSA', 'RevOps', 'AI Engineer', 'Data Engineer', 'Product']

        # Data storage
        self.linkedin_data = {}
        self.github_data = []
        self.all_skills = {}

    def load_linkedin_data(self, data_source: str):
        """
        Load LinkedIn data from file or text
        data_source can be:
        - Path to JSON file
        - Path to text file
        - Raw text string
        """
        if os.path.isfile(data_source):
            if data_source.endswith('.json'):
                self.linkedin_data = self.linkedin_parser.load_from_json(data_source)
            else:
                with open(data_source, 'r') as f:
                    text = f.read()
                self.linkedin_data = self.linkedin_parser.parse_manual_input(text)
        else:
            # Assume it's raw text
            self.linkedin_data = self.linkedin_parser.parse_manual_input(data_source)

        # Save parsed data
        output_path = os.path.join(self.data_dir, 'linkedin_data.json')
        self.linkedin_parser.save_to_json(output_path)
        print(f"✓ LinkedIn data loaded and saved to {output_path}")

    def scan_github_repos(self):
        """Scan GitHub repositories in workspace"""
        print("Scanning GitHub repositories...")
        self.github_data = self.github_scanner.analyze_repos()

        # Save analysis
        output_path = os.path.join(self.data_dir, 'github_analysis.json')
        self.github_scanner.save_analysis(output_path)
        print(f"✓ GitHub analysis complete and saved to {output_path}")

        # Extract skills from GitHub
        github_skills = self.github_scanner.extract_skills()
        return github_skills

    def extract_all_skills(self):
        """Extract and categorize all skills"""
        print("Extracting and categorizing skills...")

        # Get skills from LinkedIn
        linkedin_skills = self.linkedin_parser.get_skills()

        # Get skills from GitHub
        github_skills = self.github_scanner.extract_skills()

        # Combine all skills
        all_skills = set(linkedin_skills + github_skills)
        self.skills_extractor.add_skills(list(all_skills))

        # Save categorized skills
        self.all_skills = self.skills_extractor.get_all_categorized_skills()
        output_path = os.path.join(self.data_dir, 'categorized_skills.json')
        with open(output_path, 'w') as f:
            json.dump(self.all_skills, f, indent=2)

        print(f"✓ Extracted {len(all_skills)} unique skills across {len(self.all_skills)} categories")
        print(f"✓ Skills saved to {output_path}")

    def generate_all_resumes(self):
        """Generate resumes for all roles"""
        print("\nGenerating resumes for all roles...")

        doc_gen_resumes = DocumentGenerator(self.resumes_dir)
        resume_gen = ResumeGenerator(self.linkedin_data, self.github_data, self.all_skills)

        generated_files = []

        for role in self.roles:
            print(f"\n  Generating {role} resume...")

            # Get role-specific skills
            role_skills = self.skills_extractor.get_skills_for_role(role)

            # Get role-specific achievements
            projects = self.github_scanner.generate_project_descriptions()
            achievements = self.skills_extractor.generate_achievements(role, projects)

            # Generate resume
            resume = resume_gen.generate_resume(role, achievements)

            # Update with role-specific skills
            resume['skills'] = role_skills

            # Generate .docx
            role_slug = role.replace(' ', '_').lower()
            docx_filename = f"Resume_{role_slug}.docx"
            docx_path = doc_gen_resumes.generate_resume_docx(resume, docx_filename)
            print(f"    ✓ Created {docx_filename}")
            generated_files.append(('resume', role, 'docx', docx_path))

            # Generate .pdf
            pdf_filename = f"Resume_{role_slug}.pdf"
            pdf_path = doc_gen_resumes.generate_resume_pdf(resume, pdf_filename)
            print(f"    ✓ Created {pdf_filename}")
            generated_files.append(('resume', role, 'pdf', pdf_path))

            # Save JSON version for reference
            json_filename = f"Resume_{role_slug}.json"
            json_path = os.path.join(self.data_dir, json_filename)
            with open(json_path, 'w') as f:
                json.dump(resume, f, indent=2)

        print(f"\n✓ Generated {len(self.roles)} resumes in .docx and .pdf formats")
        return generated_files

    def generate_all_cover_letters(self):
        """Generate cover letters for all roles"""
        print("\nGenerating cover letters for all roles...")

        doc_gen_cover = DocumentGenerator(self.cover_letters_dir)
        cover_gen = CoverLetterGenerator(self.linkedin_data, self.all_skills)

        generated_files = []

        for role in self.roles:
            print(f"\n  Generating {role} cover letter...")

            # Generate cover letter
            cover_letter = cover_gen.generate_cover_letter(role)

            # Generate .docx
            role_slug = role.replace(' ', '_').lower()
            docx_filename = f"CoverLetter_{role_slug}.docx"
            docx_path = doc_gen_cover.generate_cover_letter_docx(cover_letter, docx_filename)
            print(f"    ✓ Created {docx_filename}")
            generated_files.append(('cover_letter', role, 'docx', docx_path))

            # Generate .pdf
            pdf_filename = f"CoverLetter_{role_slug}.pdf"
            pdf_path = doc_gen_cover.generate_cover_letter_pdf(cover_letter, pdf_filename)
            print(f"    ✓ Created {pdf_filename}")
            generated_files.append(('cover_letter', role, 'pdf', pdf_path))

            # Save JSON version for reference
            json_filename = f"CoverLetter_{role_slug}.json"
            json_path = os.path.join(self.data_dir, json_filename)
            with open(json_path, 'w') as f:
                json.dump(cover_letter, f, indent=2)

        print(f"\n✓ Generated {len(self.roles)} cover letters in .docx and .pdf formats")
        return generated_files

    def generate_readme(self, resume_files, cover_letter_files):
        """Generate README index file"""
        print("\nGenerating README index...")

        readme_lines = []
        readme_lines.append("# Resume Forge - Generated Documents\n")
        readme_lines.append("This directory contains tailored resumes and cover letters for multiple roles.\n")
        readme_lines.append(f"Generated on: {Path(self.data_dir).joinpath('linkedin_data.json').stat().st_mtime}\n")
        readme_lines.append("---\n")

        # Table of contents
        readme_lines.append("## Table of Contents\n")
        for role in self.roles:
            role_slug = role.replace(' ', '_').lower()
            readme_lines.append(f"- [{role}](#{role_slug})")
        readme_lines.append("")

        # Data sources section
        readme_lines.append("## Data Sources\n")
        readme_lines.append("- **LinkedIn Data**: `data/linkedin_data.json`")
        readme_lines.append("- **GitHub Analysis**: `data/github_analysis.json`")
        readme_lines.append("- **Categorized Skills**: `data/categorized_skills.json`")
        readme_lines.append("")

        # Documents by role
        readme_lines.append("## Documents by Role\n")

        for role in self.roles:
            role_slug = role.replace(' ', '_').lower()
            readme_lines.append(f"### {role}\n")

            # Resumes
            readme_lines.append("**Resume:**")
            readme_lines.append(f"- [Resume - {role} (.docx)](resumes/Resume_{role_slug}.docx)")
            readme_lines.append(f"- [Resume - {role} (.pdf)](resumes/Resume_{role_slug}.pdf)")
            readme_lines.append("")

            # Cover Letters
            readme_lines.append("**Cover Letter:**")
            readme_lines.append(f"- [Cover Letter - {role} (.docx)](cover_letters/CoverLetter_{role_slug}.docx)")
            readme_lines.append(f"- [Cover Letter - {role} (.pdf)](cover_letters/CoverLetter_{role_slug}.pdf)")
            readme_lines.append("")

        # Usage instructions
        readme_lines.append("---\n")
        readme_lines.append("## Usage Instructions\n")
        readme_lines.append("1. Choose the role that matches the position you're applying for")
        readme_lines.append("2. Open the corresponding resume and cover letter")
        readme_lines.append("3. Customize the cover letter with the specific company name and job details")
        readme_lines.append("4. Review and adjust any sections as needed for the specific application")
        readme_lines.append("")

        readme_lines.append("## Role Descriptions\n")
        readme_lines.append("- **BSA (Business Systems Analyst)**: Focus on business process analysis, requirements gathering, and technical solutions")
        readme_lines.append("- **RevOps (Revenue Operations)**: Emphasis on sales/marketing operations, automation, and revenue optimization")
        readme_lines.append("- **AI Engineer**: Highlights machine learning, AI systems, and production ML expertise")
        readme_lines.append("- **Data Engineer**: Showcases data pipeline development, ETL, and data infrastructure skills")
        readme_lines.append("- **Product**: Demonstrates product management, user research, and strategic product development")
        readme_lines.append("")

        readme_lines.append("---\n")
        readme_lines.append("*Generated by Resume Forge - Your Personal Resume Factory*\n")

        # Write README
        readme_path = os.path.join(self.output_dir, 'README.md')
        with open(readme_path, 'w') as f:
            f.write('\n'.join(readme_lines))

        print(f"✓ README generated at {readme_path}")
        return readme_path

    def run(self, linkedin_data_source: str = None):
        """Run the complete Resume Forge pipeline"""
        print("=" * 80)
        print("RESUME FORGE - Your Personal Resume Factory")
        print("=" * 80)
        print()

        # Step 1: Load LinkedIn data
        if linkedin_data_source and os.path.exists(linkedin_data_source):
            self.load_linkedin_data(linkedin_data_source)
        else:
            print("⚠ No LinkedIn data provided. Using sample data.")
            self.linkedin_data = self._create_sample_linkedin_data()
            output_path = os.path.join(self.data_dir, 'linkedin_data.json')
            with open(output_path, 'w') as f:
                json.dump(self.linkedin_data, f, indent=2)

        # Step 2: Scan GitHub repos
        self.scan_github_repos()

        # Step 3: Extract skills
        self.extract_all_skills()

        # Step 4: Generate resumes
        resume_files = self.generate_all_resumes()

        # Step 5: Generate cover letters
        cover_letter_files = self.generate_all_cover_letters()

        # Step 6: Generate README
        self.generate_readme(resume_files, cover_letter_files)

        print()
        print("=" * 80)
        print("✓ RESUME FORGE COMPLETE!")
        print("=" * 80)
        print(f"\nAll documents generated in: {self.output_dir}")
        print(f"\nGenerated {len(self.roles)} resumes and {len(self.roles)} cover letters")
        print("Each in both .docx and .pdf formats")
        print("\nCheck the README.md file for a complete index of all documents.")

    def _create_sample_linkedin_data(self):
        """Create sample LinkedIn data"""
        return {
            'name': 'Your Name',
            'headline': 'Software Engineer | Data Analyst | Product Developer',
            'summary': (
                'Experienced professional with expertise in software development, '
                'data analysis, and product management. Passionate about building '
                'solutions that solve real-world problems.'
            ),
            'experience': [
                {
                    'title': 'Software Engineer',
                    'company': 'Tech Company',
                    'start_date': 'Jan 2020',
                    'end_date': 'Present',
                    'description': 'Developed and maintained software applications.'
                }
            ],
            'education': [
                {
                    'degree': 'Bachelor of Science in Computer Science',
                    'school': 'University Name',
                    'year': '2019'
                }
            ],
            'skills': [
                'Python', 'JavaScript', 'SQL', 'Data Analysis', 'Problem Solving',
                'Project Management', 'Agile', 'Git', 'AWS', 'Docker'
            ],
            'certifications': [],
            'contact': {
                'email': 'your.email@example.com',
                'phone': '(555) 123-4567'
            },
            'linkedin_url': 'linkedin.com/in/yourprofile',
            'github_url': 'github.com/yourusername'
        }


def main():
    """Main entry point"""
    # Get LinkedIn data source from command line argument
    linkedin_source = None
    if len(sys.argv) > 1:
        linkedin_source = sys.argv[1]

    # Create and run Resume Forge
    forge = ResumeForge()
    forge.run(linkedin_source)


if __name__ == '__main__':
    main()
