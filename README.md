# Resume Forge

**Your Personal Resume Factory** - Generate tailored resumes and cover letters for multiple career roles automatically.

## Overview

Resume Forge is an intelligent system that combines your LinkedIn profile data and GitHub repository information to generate professionally formatted resumes and cover letters tailored for different career roles.

### Key Features

- **LinkedIn Integration**: Parse your LinkedIn profile data (manual input)
- **GitHub Analysis**: Automatically scan your GitHub repositories to extract projects and skills
- **Multi-Role Support**: Generate documents for 5 different career paths:
  - Business Systems Analyst (BSA)
  - Revenue Operations (RevOps)
  - AI Engineer
  - Data Engineer
  - Product Manager
- **Multiple Formats**: Each document generated in both `.docx` and `.pdf` formats
- **Smart Skills Extraction**: Automatically categorizes your skills by domain
- **Role-Specific Content**: Tailored summaries, achievements, and skill highlights for each role
- **Professional Templates**: Clean, ATS-friendly document layouts

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Prepare Your LinkedIn Data

You have two options:

**Option A: Text File (Simple)**
```bash
# Edit the template file
nano resume_forge/templates/linkedin_template.txt
# Add your information
```

**Option B: JSON File (Detailed)**
```bash
# Edit the JSON template
nano resume_forge/templates/linkedin_template.json
# Add your detailed information
```

### 3. Run Resume Forge

```bash
# With your LinkedIn data
python3 resume_forge.py resume_forge/templates/linkedin_template.txt

# Or with JSON
python3 resume_forge.py resume_forge/templates/linkedin_template.json

# Or use sample data (for testing)
python3 resume_forge.py
```

### 4. Access Your Documents

All generated documents will be in the `resume_forge/` directory:

```
resume_forge/
├── README.md              # Index of all generated documents
├── resumes/               # All resume files
│   ├── Resume_bsa.docx
│   ├── Resume_bsa.pdf
│   ├── Resume_revops.docx
│   ├── Resume_revops.pdf
│   ├── Resume_ai_engineer.docx
│   ├── Resume_ai_engineer.pdf
│   ├── Resume_data_engineer.docx
│   ├── Resume_data_engineer.pdf
│   ├── Resume_product.docx
│   └── Resume_product.pdf
├── cover_letters/         # All cover letter files
│   ├── CoverLetter_bsa.docx
│   ├── CoverLetter_bsa.pdf
│   ├── CoverLetter_revops.docx
│   ├── CoverLetter_revops.pdf
│   ├── CoverLetter_ai_engineer.docx
│   ├── CoverLetter_ai_engineer.pdf
│   ├── CoverLetter_data_engineer.docx
│   ├── CoverLetter_data_engineer.pdf
│   ├── CoverLetter_product.docx
│   └── CoverLetter_product.pdf
└── data/                  # JSON data files
    ├── linkedin_data.json
    ├── github_analysis.json
    └── categorized_skills.json
```

## System Architecture

Resume Forge consists of several modular components:

### Core Modules

1. **linkedin_parser.py**: Parses LinkedIn profile data from text or JSON
2. **github_scanner.py**: Scans local Git repositories and extracts project information
3. **skills_extractor.py**: Categorizes skills into domains (programming, cloud, data science, etc.)
4. **resume_generator.py**: Generates role-specific resume content
5. **cover_letter_generator.py**: Creates tailored cover letters for each role
6. **document_generator.py**: Converts content to professional .docx and .pdf documents
7. **resume_forge.py**: Main orchestrator that ties everything together

### Data Flow

```
LinkedIn Data → Parser → Skills Extractor
                              ↓
GitHub Repos → Scanner → Skills Extractor → Resume Generator → Documents (.docx, .pdf)
                              ↓
                       Cover Letter Generator → Documents (.docx, .pdf)
```

## Role Descriptions

### Business Systems Analyst (BSA)
- Focus: Business process analysis, requirements gathering, technical solutions
- Key Skills: Business analysis, SQL, system integration, documentation
- Best For: Bridging business and technical teams

### Revenue Operations (RevOps)
- Focus: Sales/marketing operations, automation, revenue optimization
- Key Skills: CRM platforms, automation, analytics, process optimization
- Best For: Scaling revenue operations and go-to-market efficiency

### AI Engineer
- Focus: Machine learning, AI systems, production ML
- Key Skills: Python, TensorFlow/PyTorch, MLOps, cloud ML platforms
- Best For: Building and deploying AI/ML solutions

### Data Engineer
- Focus: Data pipelines, ETL, data infrastructure
- Key Skills: SQL, Python, cloud platforms, data warehousing, Spark
- Best For: Building scalable data systems

### Product Manager
- Focus: Product strategy, user research, roadmap planning
- Key Skills: Product management, analytics, user research, stakeholder management
- Best For: Leading product development and strategy

## Customization

### Adding New Roles

Edit `resume_forge.py` and add your role to the `self.roles` list:

```python
self.roles = ['BSA', 'RevOps', 'AI Engineer', 'Data Engineer', 'Product', 'Your New Role']
```

Then add role-specific templates in:
- `resume_generator.py`: Add headline and summary templates
- `cover_letter_generator.py`: Add opening, middle, and closing paragraphs
- `skills_extractor.py`: Define relevant skill categories

### Modifying Templates

The document formatting can be customized in `document_generator.py`:
- Fonts, colors, and styles
- Section layouts
- Page margins and spacing

## Requirements

- Python 3.7+
- python-docx: Word document generation
- reportlab: PDF document generation
- Pillow: Image processing support

## Tips for Best Results

1. **LinkedIn Data**: Provide as much detail as possible for better content
2. **Skills**: Include both technical and soft skills
3. **Experience**: Add specific achievements and metrics
4. **GitHub**: Ensure your repositories have good README files
5. **Customization**: Review and customize generated documents for each application
6. **Company Names**: Update cover letters with specific company names before sending

## Troubleshooting

### Common Issues

**Issue**: Module not found errors
```bash
# Solution: Install dependencies
pip install -r requirements.txt
```

**Issue**: Permission denied on resume_forge.py
```bash
# Solution: Make it executable
chmod +x resume_forge.py
```

**Issue**: PDF generation fails
```bash
# Solution: Install reportlab with all dependencies
pip install --upgrade reportlab Pillow
```

## Output Examples

Each role gets:
- ✅ Professional resume (.docx and .pdf)
- ✅ Tailored cover letter (.docx and .pdf)
- ✅ Role-specific skills highlighting
- ✅ Relevant achievements and projects
- ✅ ATS-friendly formatting

## Development

### Project Structure

```
.
├── resume_forge.py           # Main orchestrator
├── linkedin_parser.py        # LinkedIn data parsing
├── github_scanner.py         # GitHub repo analysis
├── skills_extractor.py       # Skills categorization
├── resume_generator.py       # Resume content generation
├── cover_letter_generator.py # Cover letter generation
├── document_generator.py     # Document formatting (.docx, .pdf)
├── requirements.txt          # Python dependencies
├── README.md                 # This file
└── resume_forge/             # Output directory
    ├── templates/            # Input templates
    ├── resumes/              # Generated resumes
    ├── cover_letters/        # Generated cover letters
    └── data/                 # JSON data files
```

## License

This project is open source and available for personal use.

## Contributing

Feel free to fork and customize for your needs. Contributions welcome!

## Future Enhancements

- [ ] Direct LinkedIn API integration
- [ ] GitHub API integration for public profiles
- [ ] Web interface
- [ ] AI-powered content suggestions
- [ ] LaTeX template support
- [ ] Multi-language support
- [ ] Custom styling themes
- [ ] Job description analysis and matching

---

**Built with ❤️ for job seekers everywhere**

*Resume Forge - Forge your path to success, one tailored resume at a time.*
