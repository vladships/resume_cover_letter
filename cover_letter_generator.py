"""
Cover Letter Generator
Generates tailored cover letters for different roles
"""
from typing import Dict, List, Any
from datetime import datetime


class CoverLetterGenerator:
    """Generate role-specific cover letters"""

    def __init__(self, linkedin_data: Dict, skills: Dict):
        self.linkedin_data = linkedin_data
        self.skills = skills

    def generate_cover_letter(self, role: str, company_name: str = "[Company Name]") -> Dict[str, Any]:
        """Generate a cover letter for a specific role"""

        cover_letter = {
            'role': role,
            'date': datetime.now().strftime("%B %d, %Y"),
            'personal_info': {
                'name': self.linkedin_data.get('name', 'Your Name'),
                'contact': self.linkedin_data.get('contact', {})
            },
            'company_name': company_name,
            'body': self._generate_body(role, company_name)
        }

        return cover_letter

    def _generate_body(self, role: str, company_name: str) -> Dict[str, str]:
        """Generate cover letter body sections"""

        name = self.linkedin_data.get('name', 'Your Name')

        # Opening paragraph templates
        openings = {
            'BSA': (
                f"I am writing to express my strong interest in the Business Systems Analyst position "
                f"at {company_name}. With a proven track record of translating complex business "
                f"requirements into effective technical solutions, I am excited about the opportunity "
                f"to contribute to your organization's success through data-driven analysis and "
                f"strategic system improvements."
            ),
            'RevOps': (
                f"I am excited to apply for the Revenue Operations position at {company_name}. "
                f"With extensive experience in optimizing revenue processes, implementing automation "
                f"solutions, and driving cross-functional alignment, I am confident in my ability to "
                f"help scale your revenue operations and drive sustainable growth."
            ),
            'AI Engineer': (
                f"I am writing to express my enthusiasm for the AI Engineer position at {company_name}. "
                f"With a strong background in developing and deploying production machine learning systems, "
                f"I am eager to contribute to your AI initiatives and help build innovative solutions that "
                f"leverage cutting-edge ML technologies."
            ),
            'Data Engineer': (
                f"I am excited to apply for the Data Engineer position at {company_name}. With proven "
                f"expertise in building scalable data pipelines, optimizing data infrastructure, and "
                f"ensuring data quality, I am well-positioned to help architect and maintain robust "
                f"data systems that power your organization's analytics and decision-making."
            ),
            'Product': (
                f"I am writing to express my interest in the Product Manager position at {company_name}. "
                f"With a unique blend of technical expertise and product strategy experience, I am "
                f"passionate about building user-centric products that deliver measurable business value "
                f"and delight customers."
            )
        }

        # Middle paragraph - skills and experience
        middle_paragraphs = {
            'BSA': (
                "Throughout my career, I have successfully bridged the gap between business stakeholders "
                "and technical teams, ensuring that technology solutions align with organizational goals. "
                "My technical skills combined with strong analytical abilities enable me to identify "
                "process inefficiencies, design innovative solutions, and drive successful implementations. "
                "I excel at requirements gathering, process mapping, and creating comprehensive documentation "
                "that facilitates clear communication across all levels of the organization.\n\n"
                "I am particularly skilled in data analysis, system integration, and change management. "
                "My experience with various technologies and methodologies allows me to quickly adapt to "
                "new tools and processes while maintaining a focus on delivering business value."
            ),
            'RevOps': (
                "In my experience, I have demonstrated expertise in streamlining revenue operations across "
                "sales, marketing, and customer success functions. I specialize in implementing automation "
                "solutions that reduce manual work, building dashboards that provide actionable insights, "
                "and optimizing processes that directly impact revenue growth. My technical background "
                "enables me to integrate various platforms and tools to create a seamless revenue engine.\n\n"
                "I am particularly passionate about leveraging data to drive decision-making and have "
                "successfully implemented analytics frameworks that provide visibility into the entire "
                "customer journey. My ability to collaborate across departments ensures alignment and "
                "maximizes the impact of revenue operations initiatives."
            ),
            'AI Engineer': (
                "My experience spans the full ML lifecycle, from research and experimentation to production "
                "deployment and monitoring. I have worked with modern ML frameworks and cloud platforms to "
                "build scalable, reliable AI systems. I am proficient in model optimization, MLOps practices, "
                "and building infrastructure that supports rapid experimentation and deployment.\n\n"
                "I am particularly passionate about productionizing machine learning models and ensuring they "
                "deliver real-world value. My strong software engineering background combined with deep ML "
                "knowledge allows me to build robust, maintainable AI systems. I stay current with the latest "
                "developments in AI/ML and am always exploring new techniques to improve model performance "
                "and efficiency."
            ),
            'Data Engineer': (
                "My expertise encompasses designing and implementing ETL/ELT pipelines, optimizing database "
                "performance, and building data warehouse solutions that support analytics at scale. I have "
                "worked extensively with cloud data platforms and modern data stack tools to create reliable, "
                "efficient data infrastructure. My focus on data quality and governance ensures that "
                "downstream consumers can trust and rely on the data.\n\n"
                "I am particularly skilled at handling large-scale data processing challenges and optimizing "
                "data workflows for performance and cost efficiency. My strong programming skills and deep "
                "understanding of distributed systems enable me to build solutions that scale with growing "
                "data volumes and evolving business needs."
            ),
            'Product': (
                "My approach to product management is deeply rooted in user research, data analysis, and "
                "collaborative problem-solving. I have successfully led products from ideation through launch, "
                "working closely with engineering, design, and business stakeholders to deliver features that "
                "meet user needs and drive business outcomes. My technical background enables me to have "
                "informed discussions with engineering teams and make realistic tradeoff decisions.\n\n"
                "I am particularly passionate about using data to inform product decisions and measuring "
                "success through clear metrics. I excel at prioritizing competing demands, managing product "
                "roadmaps, and communicating product vision to both technical and non-technical audiences. "
                "My goal is always to build products that users love while achieving business objectives."
            )
        }

        # Closing paragraph
        closing = (
            f"I am excited about the opportunity to bring my skills and experience to {company_name} and "
            f"contribute to your team's success. I am confident that my technical expertise, analytical "
            f"mindset, and collaborative approach would make me a valuable addition to your organization. "
            f"I look forward to the opportunity to discuss how I can contribute to your team's goals and "
            f"help drive continued growth and innovation.\n\n"
            f"Thank you for considering my application. I am eager to learn more about this opportunity "
            f"and discuss how my background aligns with your needs."
        )

        return {
            'opening': openings.get(role, openings['BSA']),
            'middle': middle_paragraphs.get(role, middle_paragraphs['BSA']),
            'closing': closing
        }

    def format_cover_letter_text(self, cover_letter: Dict[str, Any]) -> str:
        """Format cover letter as plain text"""
        lines = []

        # Header with contact info
        personal = cover_letter['personal_info']
        lines.append(personal['name'])
        contact = personal.get('contact', {})
        if contact.get('email'):
            lines.append(contact['email'])
        if contact.get('phone'):
            lines.append(contact['phone'])
        lines.append("")
        lines.append(cover_letter['date'])
        lines.append("")

        # Recipient
        lines.append("Hiring Manager")
        lines.append(cover_letter['company_name'])
        lines.append("")

        # Salutation
        lines.append("Dear Hiring Manager,")
        lines.append("")

        # Body
        body = cover_letter['body']
        lines.append(body['opening'])
        lines.append("")
        lines.append(body['middle'])
        lines.append("")
        lines.append(body['closing'])
        lines.append("")

        # Signature
        lines.append("Sincerely,")
        lines.append("")
        lines.append(personal['name'])

        return '\n'.join(lines)
