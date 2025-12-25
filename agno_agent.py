from dotenv import load_dotenv
load_dotenv()

from agno.agent import Agent
from agno.db.sqlite import SqliteDb
from agno.models.anthropic import Claude
from agno.os import AgentOS
from agno.tools.mcp import MCPTools

# Agent configuration
agno_agent = Agent(
    name="Agno Agent",
    model=Claude(
        id="claude-3-5-sonnet-20240620"  # stable Claude Sonnet
        # api_key is auto-read from ANTHROPIC_API_KEY
    ),
    db=SqliteDb(db_file="agno.db"),
    tools=[
        MCPTools(
            transport="streamable-http",
            url="https://docs.agno.com/mcp"
        )
    ],
    add_history_to_context=True,
    markdown=True,
    instructions=(
        "You are a helpful, precise AI assistant. "
        "Use tools when useful and respond concisely."
    ),
)

# AgentOS (FastAPI)
agent_os = AgentOS(agents=[agno_agent])

# Expose FastAPI app
app = agent_os.get_app()
