# SupAgentic Security Orchestrator

A Python script to chain security tools from the hierarchical breakdown into reusable workflows.

## Available Workflows

### 1. OSINT Investigation
Combines Holehe, Sherlock, and PhoneInfoga to gather intelligence on a target.
```bash
python security_orchestrator.py osint email=target@example.com username=targetuser phone=+1234567890
```

### 2. Firmware Analysis
Uses Binwalk to extract firmware images for analysis.
```bash
python security_orchestrator.py firmware firmware_path=/path/to/firmware.bin
```

## Adding New Tools

To add a new tool:
1. Create a new class inheriting from `BaseTool`
2. Set the `name`, `executable`, and `default_args`
3. Add specific methods for common tool operations
4. Add the tool to a workflow

## Adding New Workflows

To add a new workflow:
1. Create a function that returns a `Workflow` object
2. Add steps using `workflow.add_step()`
3. Register the workflow in the `workflows` dictionary in `main()`

## Requirements

- Python 3.8+
- Individual tools must be installed and available in PATH
