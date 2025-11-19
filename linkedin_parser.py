"""
LinkedIn Data Parser
Handles manual LinkedIn data input and extraction
"""
import json
import re
from typing import Dict, List, Any


class LinkedInParser:
    """Parse LinkedIn profile data"""

    def __init__(self):
        self.data = {}

    def parse_manual_input(self, text: str) -> Dict[str, Any]:
        """
        Parse manually pasted LinkedIn data
        Expects structured text with sections like:
        - Name
        - Headline
        - Summary
        - Experience
        - Education
        - Skills
        """
        self.data = {
            'name': '',
            'headline': '',
            'summary': '',
            'experience': [],
            'education': [],
            'skills': [],
            'certifications': [],
            'contact': {}
        }

        lines = text.strip().split('\n')
        current_section = None

        for line in lines:
            line = line.strip()
            if not line:
                continue

            # Detect sections
            lower_line = line.lower()
            if 'name:' in lower_line or line.startswith('Name:'):
                self.data['name'] = line.split(':', 1)[1].strip()
            elif 'headline:' in lower_line:
                self.data['headline'] = line.split(':', 1)[1].strip()
            elif 'summary:' in lower_line or 'about:' in lower_line:
                current_section = 'summary'
                if ':' in line:
                    self.data['summary'] = line.split(':', 1)[1].strip()
            elif 'experience:' in lower_line:
                current_section = 'experience'
            elif 'education:' in lower_line:
                current_section = 'education'
            elif 'skills:' in lower_line:
                current_section = 'skills'
                if ':' in line:
                    skills_text = line.split(':', 1)[1].strip()
                    self.data['skills'] = [s.strip() for s in skills_text.split(',')]
            elif 'certifications:' in lower_line or 'certificates:' in lower_line:
                current_section = 'certifications'
            elif current_section == 'summary':
                self.data['summary'] += ' ' + line
            elif current_section == 'skills':
                self.data['skills'].extend([s.strip() for s in line.split(',')])

        return self.data

    def load_from_json(self, json_path: str) -> Dict[str, Any]:
        """Load LinkedIn data from JSON file"""
        with open(json_path, 'r') as f:
            self.data = json.load(f)
        return self.data

    def save_to_json(self, output_path: str):
        """Save parsed data to JSON"""
        with open(output_path, 'w') as f:
            json.dump(self.data, f, indent=2)

    def get_skills(self) -> List[str]:
        """Extract all skills"""
        return self.data.get('skills', [])

    def get_experience(self) -> List[Dict]:
        """Get work experience"""
        return self.data.get('experience', [])

    def get_education(self) -> List[Dict]:
        """Get education history"""
        return self.data.get('education', [])
