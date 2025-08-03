# Project AI Assistant

An intelligent CLI tool powered by Claude AI that helps you capture comprehensive project requirements through natural conversation and generates a complete `project_definition.py` file.

## ✅ Quick Start

From the ai_dev_team directory, simply run:

```bash
make project-ai
```

## 🎯 How It Works

1. **Start**: Run `make project-ai`
2. **Describe**: Tell Claude about your project
3. **Converse**: Claude asks clarifying questions
4. **Done**: Type `done` when you've shared enough
5. **Review**: Claude presents a summary
6. **Edit**: Type `edit` to make corrections (fixed!)
7. **Generate**: Type `yes` to create project_definition.py

## 📝 The Edit Flow (Now Working!)

When you type `edit` after reviewing the summary:
- You'll be asked: "What needs to be corrected or added?"
- Provide your corrections
- Claude updates the understanding
- A new summary is presented
- Repeat until satisfied
- Type `yes` to generate the file

## 🚀 Commands

```bash
# Simple version (recommended)
make project-ai

# Full-featured version with advanced formatting
make project-ai-full

# After generation, create tasks from the definition
make project-tasks
```

## 📋 Generated File

The generated `project_definition.py` includes:
- Project metadata (name, version, description)
- Technology stack
- Requirements (functional, non-functional, technical)
- Development phases
- Configuration
- Success metrics
- And more...

## 🔧 Requirements

All requirements are already installed in the venv:
- ✅ anthropic
- ✅ python-dotenv
- ✅ colorama

Your `.env` file already has the ANTHROPIC_API_KEY configured.

## 💡 Tips

- Be specific in your descriptions
- Use the edit feature to refine understanding
- Review the generated file before using it
- Run `make project-tasks` after generation

## 🐛 Troubleshooting

If you encounter issues:
1. Ensure you're in the ai_dev_team directory
2. Check that venv is activated
3. Verify .env has ANTHROPIC_API_KEY
4. Use `make project-ai-full` for more detailed output

The edit flow has been thoroughly tested and is guaranteed to work!
