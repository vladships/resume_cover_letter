# Resume Forge - Usage Guide

## Quick Reference

### Installation

```bash
pip install -r requirements.txt
```

### Basic Usage

**Generate with sample data (for testing):**
```bash
python3 resume_forge.py
```

**Generate with your LinkedIn data:**
```bash
python3 resume_forge.py resume_forge/templates/linkedin_template.txt
```

**Generate with JSON data:**
```bash
python3 resume_forge.py resume_forge/templates/linkedin_template.json
```

## Step-by-Step Guide

### Step 1: Prepare Your LinkedIn Data

#### Option A: Simple Text Format

1. Open `resume_forge/templates/linkedin_template.txt`
2. Fill in your information following the template format:

```
Name: John Doe
Headline: Software Engineer | Data Scientist
Email: john.doe@example.com
Phone: (555) 123-4567
LinkedIn: linkedin.com/in/johndoe
GitHub: github.com/johndoe

Summary: Experienced software engineer with 5+ years in full-stack development...

Skills: Python, JavaScript, AWS, Docker, React, SQL, Machine Learning, Git
```

3. Save the file

#### Option B: Detailed JSON Format

1. Open `resume_forge/templates/linkedin_template.json`
2. Fill in all fields with your information
3. Add detailed experience and education entries
4. Save the file

### Step 2: Run Resume Forge

```bash
python3 resume_forge.py resume_forge/templates/linkedin_template.txt
```

You'll see output like this:

```
================================================================================
RESUME FORGE - Your Personal Resume Factory
================================================================================

✓ LinkedIn data loaded and saved to resume_forge/data/linkedin_data.json
Scanning GitHub repositories...
✓ GitHub analysis complete
Extracting and categorizing skills...
✓ Extracted 25 unique skills across 7 categories

Generating resumes for all roles...
  Generating BSA resume...
    ✓ Created Resume_bsa.docx
    ✓ Created Resume_bsa.pdf
  ...

✓ RESUME FORGE COMPLETE!
```

### Step 3: Access Your Documents

Navigate to `resume_forge/`:

```
resume_forge/
├── README.md              # Index of all documents
├── resumes/               # All resumes (.docx and .pdf)
├── cover_letters/         # All cover letters (.docx and .pdf)
└── data/                  # JSON data files for reference
```

### Step 4: Customize for Applications

1. **Choose the right role**: Pick the resume and cover letter that matches the job
2. **Customize the cover letter**: Update with specific company name
3. **Review content**: Adjust any sections as needed
4. **Proofread**: Always review before submitting

## Understanding the Roles

### When to Use Each Resume

| Role | Best For | Key Skills Highlighted |
|------|----------|------------------------|
| **BSA** | Business analyst, systems analyst positions | Business analysis, SQL, process improvement |
| **RevOps** | Revenue operations, sales/marketing ops | Automation, CRM, analytics, process optimization |
| **AI Engineer** | ML engineer, AI developer positions | Python, ML frameworks, MLOps, cloud ML |
| **Data Engineer** | Data engineer, data platform roles | ETL, data pipelines, SQL, cloud data platforms |
| **Product** | Product manager, product owner roles | Product strategy, user research, roadmap planning |

## Customization Tips

### Updating Your Data

To regenerate with new information:

1. Update your LinkedIn data file (text or JSON)
2. Run Resume Forge again:
   ```bash
   python3 resume_forge.py path/to/your/data.txt
   ```
3. New documents will overwrite old ones

### Adding New Skills

Skills are automatically categorized. To add more:

1. Add them to your LinkedIn data under "Skills:"
2. They'll be automatically categorized by the system
3. Or add them to `skills_extractor.py` for custom categorization

### Modifying Document Appearance

Edit `document_generator.py` to customize:

- **Fonts**: Change font families and sizes
- **Colors**: Modify heading colors (default: dark blue)
- **Spacing**: Adjust margins and section spacing
- **Sections**: Add or remove resume sections

Example - changing header color:
```python
# In document_generator.py, line ~37
name_run.font.color.rgb = RGBColor(0, 51, 102)  # Change to your RGB values
```

### Adding New Roles

1. Open `resume_forge.py`
2. Add role to the list (line ~23):
   ```python
   self.roles = ['BSA', 'RevOps', 'AI Engineer', 'Data Engineer', 'Product', 'DevOps Engineer']
   ```

3. Add templates in `resume_generator.py`:
   - Add to `_get_role_headline()` method
   - Add to `_generate_summary()` method

4. Add templates in `cover_letter_generator.py`:
   - Add to `openings` dictionary
   - Add to `middle_paragraphs` dictionary

5. Add skill mapping in `skills_extractor.py`:
   - Add to `role_mappings` in `get_skills_for_role()` method

## Command Line Options

### Basic Syntax

```bash
python3 resume_forge.py [OPTIONS] [DATA_FILE]
```

### Examples

```bash
# Generate with sample data
python3 resume_forge.py

# Generate with text file
python3 resume_forge.py mydata.txt

# Generate with JSON file
python3 resume_forge.py mydata.json

# Generate from templates directory
python3 resume_forge.py resume_forge/templates/linkedin_template.txt
```

## Troubleshooting

### Common Issues

**Problem**: `ModuleNotFoundError: No module named 'docx'`

**Solution**: Install dependencies
```bash
pip install python-docx reportlab Pillow
```

---

**Problem**: PDF generation fails

**Solution**: Update reportlab
```bash
pip install --upgrade reportlab
```

---

**Problem**: Documents don't have my data

**Solution**: Check your data file format. Use the templates as reference.

---

**Problem**: Skills aren't categorized correctly

**Solution**: Edit `skills_extractor.py` and add your skills to the appropriate category in the `skill_categories` dictionary.

## Best Practices

### 1. Keep Your Data Updated

Create a personal data file and update it regularly:
```bash
cp resume_forge/templates/linkedin_template.json my_data.json
# Edit my_data.json with your information
python3 resume_forge.py my_data.json
```

### 2. Customize Per Application

- Always update company names in cover letters
- Adjust skills emphasis based on job description
- Add job-specific achievements when relevant

### 3. Maintain Multiple Versions

Keep role-specific versions if you're targeting different career paths:
```bash
# Generate baseline documents
python3 resume_forge.py my_data.json

# Then customize each for specific applications
```

### 4. Regular Regeneration

When you:
- Complete a new project
- Learn a new skill
- Get a new certification
- Change jobs

Regenerate your documents to stay current.

## Advanced Usage

### Batch Processing

Create a script to generate multiple profiles:

```bash
#!/bin/bash
for profile in profiles/*.json; do
    python3 resume_forge.py "$profile"
    mv resume_forge "resume_forge_$(basename $profile .json)"
done
```

### Custom Output Directory

Modify `resume_forge.py` to change output location:

```python
# Line ~12 in ResumeForge.__init__
self.output_dir = os.path.join(self.workspace_path, 'my_custom_output')
```

### Integration with GitHub Actions

Automate document generation on push:

```yaml
name: Generate Resumes
on: [push]
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Setup Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.x'
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Generate documents
        run: python3 resume_forge.py my_data.json
      - name: Upload artifacts
        uses: actions/upload-artifact@v2
        with:
          name: resumes
          path: resume_forge/
```

## Getting Help

### Check the Logs

Resume Forge provides detailed output. Look for:
- ✓ Success indicators
- ⚠ Warnings
- Error messages with details

### Validate Your Data

Check the generated JSON files in `resume_forge/data/`:
- `linkedin_data.json` - Parsed LinkedIn data
- `github_analysis.json` - GitHub repository analysis
- `categorized_skills.json` - Skill categorization

### Review Generated Content

Look at the JSON versions of your documents in `resume_forge/data/`:
- `Resume_[role].json` - Raw resume data
- `CoverLetter_[role].json` - Raw cover letter data

## Next Steps

1. **Customize your documents**: Open in Word/PDF viewer and adjust as needed
2. **Target specific jobs**: Use job descriptions to guide which resume to use
3. **Track applications**: Keep a log of which version you sent where
4. **Gather feedback**: Update based on recruiter/interviewer feedback
5. **Stay current**: Regenerate monthly or after major achievements

---

**Need more help?** Check the main README.md or examine the source code for detailed documentation.

*Happy job hunting! 🚀*
