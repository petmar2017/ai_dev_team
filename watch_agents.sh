#\!/bin/bash
echo "═══════════════════════════════════════════════════════════"
echo "📌 IMPORTANT: When viewing agents:"
echo "   ✅ Press Ctrl+B then D to detach (keeps session running)"
echo "   ❌ DO NOT press Ctrl+C (kills the session!)"
echo "═══════════════════════════════════════════════════════════"
echo ""
echo "🤖 AI Agent Monitor - Choose an option:"
echo "1. Connect to Lead Developer"
echo "2. Connect to FastAPI Developer" 
echo "3. Connect to MCP Server Developer"
echo "4. Connect to Make Command Builder"
echo "5. Connect to Documentation Developer"
echo "6. Connect to E2E Tester"
echo "7. Connect to Jupyter Developer"
echo "8. Monitor Dashboard"
echo "9. View Workspace"
echo ""
read -p "Enter choice (1-9): " choice

case $choice in
    1) tmux attach-session -t ai_agent_lead_developer ;;
    2) tmux attach-session -t ai_agent_fastapi_developer ;;
    3) tmux attach-session -t ai_agent_mcp_server_developer ;;
    4) tmux attach-session -t ai_agent_make_command_builder ;;
    5) tmux attach-session -t ai_agent_documentation_developer ;;
    6) tmux attach-session -t ai_agent_e2e_tester ;;
    7) tmux attach-session -t ai_agent_jupyter_developer ;;
    8) make monitor ;;
    9) watch -n 2 "ls -la workspace/ 2>/dev/null || echo \"Workspace not created yet\"" ;;
    *) echo "Invalid choice" ;;
esac
