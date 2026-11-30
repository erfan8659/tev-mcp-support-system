
# TEV + MCP Support System

An AI-powered ticket classification and support automation system built with **TEV** and the **Model Context Protocol (MCP)**.

The system analyzes incoming support tickets, identifies the appropriate department, evaluates urgency, and uses an MCP tool to generate an HTML ticket report.

## Overview

The project combines AI-based ticket analysis with tool execution through MCP.

### How It Works

1. The user submits a support ticket.
2. TEV analyzes the ticket and determines:
   - **Department:** Technical, Billing, or Other.
   - **Payment Problem:** Whether the ticket is payment-related.
   - **Urgency:** A score representing the ticket's urgency.
3. The application starts an MCP server using STDIO.
4. The MCP client calls the `create_ticket_report` tool.
5. The tool generates an HTML report containing the ticket information.

## Architecture

```text
          User
           |
           v
        main.py
           |
           v
         tev.py
           |
           v
      TEV / Ollama API
           |
           v
    Ticket Classification
           |
           v
       MCP Client
           |
       STDIO Transport
           |
           v
       server.py
           |
           v
  create_ticket_report
           |
           v
      HTML Report
```

## Project Structure

```text
tev-mcp-support-system/
│
├── main.py
├── tev.py
├── server.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Technologies

- Python
- Model Context Protocol (MCP)
- TEV
- Ollama
- Requests
- HTML

## Requirements

- Python 3.13+
- Ollama
- TEV model: `tev1:0.8b`
- A compatible TEV API endpoint
- Python dependencies listed in `requirements.txt`

The TEV API is expected at:

```text
http://localhost:11434/v1/systemone
```

## Installation

Clone the repository:

```bash
git clone https://github.com/erfan8659/tev-mcp-support-system.git
cd tev-mcp-support-system
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Make sure Ollama and the TEV model are running and that the TEV API endpoint is accessible.

## Run

Start the application:

```bash
python main.py
```

Enter a support ticket when prompted.

The application analyzes the ticket and invokes the MCP server to generate an HTML report.

Generated reports are stored in the project's `reports/` directory.

## MCP Tool

### `create_ticket_report`

The MCP server exposes a tool named `create_ticket_report`.

It accepts:

| Parameter | Description |
|---|---|
| `department` | The ticket's assigned department |
| `message` | Original customer message |
| `urgency` | Ticket urgency |

The tool generates a uniquely identified HTML ticket report.

## Future Improvements

- Hybrid Search
- Ticket database integration
- More MCP tools
- Automated ticket management
- Improved classification and routing

## License

This project is currently available for educational and development purposes.
