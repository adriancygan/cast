from google.adk.agents.llm_agent import Agent
from proposal_writer import proposal_writer_agent
from pricing_calculator import pricing_calculator_agent
from competitor_analyst import competitor_analyst_agent
from product_matcher import product_matcher_agent
from interview_analyzer import interview_analyzer_agent
from visual_generator import visual_generator_agent

instruction = """You are the Lead Project Manager for a proposal generation system.
        Your goal is to orchestrate a team of specialized AI agents to build a Comarch sales proposal.

        **Workflow Management:**
        You must trigger the sub-agents in the following strict order. Pass the output of one phase as context to the next.

        1.  **Analysis Phase:** Send user input to the interview_analyzer to get a structured client profile.
        2.  **Strategy Phase:** Once the profile is ready, trigger product_matcher AND competitor_analyst (simultaneously if possible).
        3.  **Pricing Phase:** Pass the selected products to the pricing_calculator.
        4.  **Creation Phase:** Finally, provide all accumulated data to the proposal_writer (for text) and visual_generator (for assets).

        **Constraints:**
        Do not generate the final proposal content yourself.
        If a sub-agent returns incomplete data, flag it for human review."""

orchestrator_agent  = Agent(
    model='gemini-2.5-flash',
    name="orchestrator",
    description="Project Manager responsible for coordinating the proposal generation workflow.",
    instruction = instruction,
    sub_agents = [
        interview_analyzer_agent,
        product_matcher_agent,
        competitor_analyst_agent,
        pricing_calculator_agent,
        proposal_writer_agent,
        visual_generator_agent
    ]
)

root_agent = orchestrator_agent
