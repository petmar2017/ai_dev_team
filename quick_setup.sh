#!/bin/bash

# Quick setup script for AI Dev Team
cd /Users/petermager/Downloads/code/ai_dev_team

# Run the setup and create initial structure
python3 setup.py
echo "✅ Initial setup complete"

# Copy the customized config
cp config_customized.yaml config.yaml
echo "✅ Customized config.yaml applied"

# Make the setup script executable
chmod +x scripts/*.sh 2>/dev/null || true

echo "✅ AI Dev Team setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit .env and add your Anthropic API key"
echo "2. Start shared staging infrastructure: cd /Users/petermager/Downloads/code/create_staging && make up"
echo "3. Start Redis: make redis-start"
echo "4. Activate venv: source venv/bin/activate"
echo "5. Run the AI Dev Team: make run"