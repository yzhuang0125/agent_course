from agent_framework.devui import serve
from my_agent import agent

# Launch DevUI
serve(entities=[agent], auto_open=True, auth_enabled=False)
# Opens browser to http://localhost:8080