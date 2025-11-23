# Agent SDK Playground with Skills

This is a playground for exploring Anthropic's "Agent Skills" concept using the `claude-agent-sdk`.

## Setup

1.  **Install Dependencies**:

    ```bash
    poetry install
    ```

2.  **Environment Variables**:
    Create a `.env` file in the root directory and add your Anthropic API key:
    ```
    ANTHROPIC_API_KEY=sk-ant-...
    ```

## Running the Playground

Run the agent:

```bash
poetry run python main.py
```

## How it Works

- **Skills Directory**: The `skills/` directory contains "skills", which are folders with a `SKILL.md` file.
- **SKILL.md**: Defines the skill with frontmatter (name, description) and instructions.
- **Skill Discovery**: On startup, `main.py` scans for skills and injects their metadata into the System Prompt.
- **Execution**: The agent can "read" the full `SKILL.md` if it thinks the skill is relevant, and then execute the tools/scripts referenced therein.

## Included Skills

- **Customer Support Helper** (`skills/cs_helper`):
  - Can look up order details (`order_tools.py`).
  - Has knowledge of refund policies (`policy.md`).
- **SOP Manager** (`skills/sops`):
  - Allows searching and following Standard Operating Procedures.
  - Includes procedures for **Account Lockout** and **High Value Refunds**.
  - Uses `sop_search.py` to find relevant documents.

## Example Usage

### Basic Order Check

> "Check the status of order ORD-123 and tell me if I can get a refund."

### Complex Procedure

> "I'm locked out of my account and I don't know what to do."

The agent should:

1.  Identify the **SOP Manager** skill is relevant.
2.  Read `skills/sops/SKILL.md`.
3.  Run `python skills/sops/sop_search.py "lockout"`.
4.  Read the `account_lockout.md` procedure.
5.  Follow the steps (verify identity, etc.).
