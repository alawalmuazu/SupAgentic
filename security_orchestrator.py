#!/usr/bin/env python3
"""
Security Tool Orchestrator for SupAgentic
Combines tools from the hierarchical breakdown into reusable workflows
"""

import os
import sys
import subprocess
import json
from pathlib import Path
from urllib.parse import urlparse
from typing import List, Dict, Any, Optional, Callable
from dataclasses import dataclass

# Import INEC client
from inec_client import INECPortalClient

# Fix Windows console encoding
if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# Configuration
SCRIPT_DIR = Path(__file__).parent
TOOLS_DIR = SCRIPT_DIR / "tools"


@dataclass
class ToolResult:
    """Result from a tool execution"""
    tool_name: str
    success: bool
    stdout: str
    stderr: str
    output_path: Optional[Path] = None


class BaseTool:
    """Base class for security tools"""
    name: str = ""
    directory: Path = Path()
    executable: str = ""
    default_args: List[str] = ()
    use_python_module: bool = False

    def __init__(self):
        self.directory = TOOLS_DIR / self.name.lower().replace(" ", "-").replace("_", "-")

    def run(self, args: Optional[List[str]] = None, cwd: Optional[Path] = None) -> ToolResult:
        """Run the tool with given arguments"""
        cmd_args = list(self.default_args) + (args or [])
        if self.use_python_module:
            cmd = [sys.executable, "-m", self.executable] + cmd_args
        else:
            cmd = [self.executable] + cmd_args
        working_dir = cwd or self.directory

        # For Windows shell=True, we need a single string command
        if sys.platform == "win32":
            # Quote each part to handle spaces
            quoted = []
            for part in cmd:
                if " " in part:
                    quoted.append(f'"{part}"')
                else:
                    quoted.append(part)
            cmd_str = " ".join(quoted)
        else:
            cmd_str = cmd

        try:
            result = subprocess.run(
                cmd_str if sys.platform == "win32" else cmd,
                cwd=working_dir,
                capture_output=True,
                text=True,
                timeout=300,  # 5-minute timeout
                shell=sys.platform == "win32"
            )
            return ToolResult(
                tool_name=self.name,
                success=result.returncode == 0,
                stdout=result.stdout,
                stderr=result.stderr
            )
        except FileNotFoundError:
            return ToolResult(
                tool_name=self.name,
                success=False,
                stdout="",
                stderr=f"Executable not found: {self.executable}"
            )
        except Exception as e:
            return ToolResult(
                tool_name=self.name,
                success=False,
                stdout="",
                stderr=str(e)
            )


class NucleiTool(BaseTool):
    name = "Nuclei"
    default_args = []

    def __init__(self):
        super().__init__()
        # Set the executable path directly
        nuclei_bin_dir = TOOLS_DIR / "nuclei_bin"
        if nuclei_bin_dir.exists():
            for ext in [".exe", ""]:
                candidate = nuclei_bin_dir / f"nuclei{ext}"
                if candidate.exists():
                    self.executable = str(candidate)
                    break

    def scan_target(self, target: str, templates: Optional[str] = None) -> ToolResult:
        args = ["-target", target, "-silent"]  # Silent mode for cleaner output
        if templates:
            args.extend(["-templates", templates])
        return self.run(args)


class HoleheTool(BaseTool):
    name = "Holehe"
    executable = "holehe"
    default_args = []
    use_python_module = True

    def check_email(self, email: str) -> ToolResult:
        return self.run([email])


class SherlockTool(BaseTool):
    name = "Sherlock"
    executable = "sherlock_project"
    default_args = []
    use_python_module = True

    def search_username(self, username: str) -> ToolResult:
        return self.run([username])


class PhoneInfogaTool(BaseTool):
    name = "PhoneInfoga"
    executable = "phoneinfoga"
    default_args = []

    def scan_number(self, number: str) -> ToolResult:
        return self.run(["scan", "-n", number])


class BinwalkTool(BaseTool):
    name = "Binwalk"
    executable = "binwalk"
    default_args = []

    def extract_firmware(self, firmware_path: Path, output_dir: Path) -> ToolResult:
        output_dir.mkdir(exist_ok=True, parents=True)
        return self.run(["-e", "-C", str(output_dir), str(firmware_path)])


class INECTool:
    """Tool for interacting with the INEC Recruitment Portal"""
    name = "INEC Portal"
    
    def __init__(self, base_url: Optional[str] = None):
        self.client = INECPortalClient(base_url=base_url) if base_url else INECPortalClient()

    def _is_external_target(self) -> bool:
        try:
            parsed = urlparse(self.client.base_url)
            host = (parsed.hostname or "").lower()
            return host not in {"localhost", "127.0.0.1"}
        except Exception:
            return True

    def _external_allowed(self) -> bool:
        return os.environ.get("SUPAGENTIC_ALLOW_EXTERNAL", "").strip() in {"1", "true", "TRUE", "yes", "YES"}
    
    def login(self, email: str, nin: str) -> ToolResult:
        """Log in to the INEC portal"""
        if self._is_external_target() and not self._external_allowed():
            return ToolResult(
                tool_name=self.name,
                success=False,
                stdout="",
                stderr="External targets are disabled. Set SUPAGENTIC_ALLOW_EXTERNAL=1 to enable."
            )
        success = self.client.login(email, nin)
        return ToolResult(
            tool_name=self.name,
            success=success,
            stdout=f"Logged in as {email}" if success else "",
            stderr="" if success else "Login failed"
        )
    
    def get_profile(self) -> ToolResult:
        """Get candidate profile"""
        if self._is_external_target() and not self._external_allowed():
            return ToolResult(
                tool_name=self.name,
                success=False,
                stdout="",
                stderr="External targets are disabled. Set SUPAGENTIC_ALLOW_EXTERNAL=1 to enable."
            )
        profile = self.client.get_profile()
        return ToolResult(
            tool_name=self.name,
            success=bool(profile),
            stdout=json.dumps(profile, indent=2) if profile else "",
            stderr="" if profile else "Failed to fetch profile"
        )
    
    def get_id(self) -> ToolResult:
        """Get candidate ID"""
        if self._is_external_target() and not self._external_allowed():
            return ToolResult(
                tool_name=self.name,
                success=False,
                stdout="",
                stderr="External targets are disabled. Set SUPAGENTIC_ALLOW_EXTERNAL=1 to enable."
            )
        profile = self.client.get_profile()
        if profile and '_id' in profile:
            candidate_id = profile['_id']
            return ToolResult(
                tool_name=self.name,
                success=True,
                stdout=f"Candidate ID: {candidate_id}",
                stderr=""
            )
        return ToolResult(
            tool_name=self.name,
            success=False,
            stdout="",
            stderr="Failed to fetch candidate ID"
        )
    
    def get_progress(self) -> ToolResult:
        """Get application progress"""
        if self._is_external_target() and not self._external_allowed():
            return ToolResult(
                tool_name=self.name,
                success=False,
                stdout="",
                stderr="External targets are disabled. Set SUPAGENTIC_ALLOW_EXTERNAL=1 to enable."
            )
        progress = self.client.get_general_progress()
        return ToolResult(
            tool_name=self.name,
            success=bool(progress),
            stdout=json.dumps(progress, indent=2) if progress else "",
            stderr="" if progress else "Failed to fetch progress"
        )
    
    def get_notice(self) -> ToolResult:
        """Get notice status"""
        if self._is_external_target() and not self._external_allowed():
            return ToolResult(
                tool_name=self.name,
                success=False,
                stdout="",
                stderr="External targets are disabled. Set SUPAGENTIC_ALLOW_EXTERNAL=1 to enable."
            )
        notice = self.client.get_notice_status()
        return ToolResult(
            tool_name=self.name,
            success=bool(notice),
            stdout=json.dumps(notice, indent=2) if notice else "",
            stderr="" if notice else "Failed to fetch notice"
        )
    
    def get_application_progress(self) -> ToolResult:
        """Get detailed application progress"""
        if self._is_external_target() and not self._external_allowed():
            return ToolResult(
                tool_name=self.name,
                success=False,
                stdout="",
                stderr="External targets are disabled. Set SUPAGENTIC_ALLOW_EXTERNAL=1 to enable."
            )
        progress = self.client.get_application_progress()
        return ToolResult(
            tool_name=self.name,
            success=bool(progress),
            stdout=json.dumps(progress, indent=2) if progress else "",
            stderr="" if progress else "Failed to fetch application progress"
        )
    
    def get_vacancy_status(self) -> ToolResult:
        """Get vacancy status"""
        if self._is_external_target() and not self._external_allowed():
            return ToolResult(
                tool_name=self.name,
                success=False,
                stdout="",
                stderr="External targets are disabled. Set SUPAGENTIC_ALLOW_EXTERNAL=1 to enable."
            )
        status = self.client.get_vacancy_status()
        return ToolResult(
            tool_name=self.name,
            success=bool(status),
            stdout=json.dumps(status, indent=2) if status else "",
            stderr="" if status else "Failed to fetch vacancy status"
        )
    
    def upload_document(self, doc_type: str, file_path: str) -> ToolResult:
        """Upload a document"""
        if self._is_external_target() and not self._external_allowed():
            return ToolResult(
                tool_name=self.name,
                success=False,
                stdout="",
                stderr="External targets are disabled. Set SUPAGENTIC_ALLOW_EXTERNAL=1 to enable."
            )
        success = self.client.upload_document(doc_type, file_path)
        return ToolResult(
            tool_name=self.name,
            success=success,
            stdout=f"Uploaded {doc_type}" if success else "",
            stderr="" if success else f"Failed to upload {doc_type}"
        )


class Workflow:
    """Defines a sequence of tool executions"""
    name: str
    description: str
    steps: List[Callable[[Dict[str, Any]], ToolResult]]

    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
        self.steps = []

    def add_step(self, step: Callable[[Dict[str, Any]], ToolResult]):
        self.steps.append(step)

    def run(self, context: Dict[str, Any]) -> List[ToolResult]:
        """Execute all steps in the workflow"""
        results = []
        print(f"\n[*] Running workflow: {self.name}")
        print(f"[*] Description: {self.description}")
        print("-" * 80)

        for i, step in enumerate(self.steps, 1):
            print(f"\nStep {i}/{len(self.steps)}: Executing...")
            result = step(context)
            results.append(result)

            if result.success:
                print(f"[+] {result.tool_name} completed successfully")
            else:
                print(f"[-] {result.tool_name} failed: {result.stderr[:200]}")
                # Optional: stop on failure
                # break

        return results


def create_osint_workflow() -> Workflow:
    """Create an OSINT workflow"""
    workflow = Workflow(
        name="OSINT Investigation",
        description="Gather intelligence using multiple OSINT tools"
    )

    # Step 1: Check email with Holehe
    def step1(context: Dict[str, Any]) -> ToolResult:
        email = context.get("email", "test@example.com")
        return HoleheTool().check_email(email)
    workflow.add_step(step1)

    # Step 2: Search username with Sherlock
    def step2(context: Dict[str, Any]) -> ToolResult:
        username = context.get("username", "testuser")
        return SherlockTool().search_username(username)
    workflow.add_step(step2)

    # Step 3: Scan phone number with PhoneInfoga
    def step3(context: Dict[str, Any]) -> ToolResult:
        number = context.get("phone", "+1234567890")
        return PhoneInfogaTool().scan_number(number)
    workflow.add_step(step3)

    return workflow


def create_firmware_analysis_workflow() -> Workflow:
    """Create a firmware analysis workflow"""
    workflow = Workflow(
        name="Firmware Analysis",
        description="Extract and analyze firmware images"
    )

    # Step 1: Extract firmware with Binwalk
    def step1(context: Dict[str, Any]) -> ToolResult:
        firmware_path = context.get("firmware_path")
        if not firmware_path:
            return ToolResult("Binwalk", False, "", "No firmware path provided")
        output_dir = SCRIPT_DIR / "firmware_output"
        return BinwalkTool().extract_firmware(Path(firmware_path), output_dir)
    workflow.add_step(step1)

    return workflow


def create_inec_workflow() -> Workflow:
    """Create an INEC portal workflow"""
    workflow = Workflow(
        name="INEC Portal",
        description="Interact with the INEC Recruitment Portal"
    )
    inec_tool = INECTool()

    # Step 1: Log in to INEC portal
    def step1(context: Dict[str, Any]) -> ToolResult:
        email = context.get("email")
        nin = context.get("nin")
        if not email or not nin:
            return ToolResult("INEC Portal", False, "", "Email and NIN required")
        return inec_tool.login(email, nin)
    workflow.add_step(step1)

    # Step 2: Get profile
    def step2(context: Dict[str, Any]) -> ToolResult:
        return inec_tool.get_profile()
    workflow.add_step(step2)

    # Step 3: Get progress
    def step3(context: Dict[str, Any]) -> ToolResult:
        return inec_tool.get_progress()
    workflow.add_step(step3)

    # Step 4: Get detailed application progress
    def step4(context: Dict[str, Any]) -> ToolResult:
        return inec_tool.get_application_progress()
    workflow.add_step(step4)

    # Step 5: Get vacancy status
    def step5(context: Dict[str, Any]) -> ToolResult:
        return inec_tool.get_vacancy_status()
    workflow.add_step(step5)

    # Step 6: Get notice
    def step6(context: Dict[str, Any]) -> ToolResult:
        return inec_tool.get_notice()
    workflow.add_step(step6)

    # Optional: Upload a document if provided
    def step7(context: Dict[str, Any]) -> ToolResult:
        doc_type = context.get("doc_type")
        file_path = context.get("file_path")
        if doc_type and file_path:
            return inec_tool.upload_document(doc_type, file_path)
        return ToolResult("INEC Portal", True, "No document upload requested", "")
    workflow.add_step(step7)

    return workflow


def create_inec_security_test_workflow() -> Workflow:
    """Create a comprehensive security test workflow for INEC Recruitment Portal"""
    workflow = Workflow(
        name="INEC Security Test",
        description="Comprehensive security testing using SupAgentic tools ecosystem"
    )
    inec_tool = INECTool()
    nuclei_tool = NucleiTool()
    holehe_tool = HoleheTool()
    sherlock_tool = SherlockTool()
    phoneinfoga_tool = PhoneInfogaTool()

    # Step 1: Scan target with Nuclei
    def step1(context: Dict[str, Any]) -> ToolResult:
        target = context.get("target", "https://recruitment.inecnigeria.org")
        return nuclei_tool.scan_target(target)
    workflow.add_step(step1)

    # Step 2: Check email with Holehe (if provided)
    def step2(context: Dict[str, Any]) -> ToolResult:
        email = context.get("email")
        if email:
            return holehe_tool.check_email(email)
        return ToolResult("Holehe", True, "No email provided, skipping", "")
    workflow.add_step(step2)

    # Step 3: Search username with Sherlock (if provided)
    def step3(context: Dict[str, Any]) -> ToolResult:
        username = context.get("username")
        if username:
            return sherlock_tool.search_username(username)
        return ToolResult("Sherlock", True, "No username provided, skipping", "")
    workflow.add_step(step3)

    # Step 4: Scan phone number with PhoneInfoga (if provided)
    def step4(context: Dict[str, Any]) -> ToolResult:
        phone = context.get("phone")
        if phone:
            return phoneinfoga_tool.scan_number(phone)
        return ToolResult("PhoneInfoga", True, "No phone provided, skipping", "")
    workflow.add_step(step4)

    # Step 5: Log in to INEC portal
    def step5(context: Dict[str, Any]) -> ToolResult:
        email = context.get("email")
        nin = context.get("nin")
        if email and nin:
            return inec_tool.login(email, nin)
        return ToolResult("INEC Portal", True, "No email/NIN provided, skipping login", "")
    workflow.add_step(step5)

    # Step 6: Get INEC profile (if logged in)
    def step6(context: Dict[str, Any]) -> ToolResult:
        email = context.get("email")
        nin = context.get("nin")
        if email and nin:
            return inec_tool.get_profile()
        return ToolResult("INEC Portal", True, "Skipping profile (no login)", "")
    workflow.add_step(step6)

    return workflow


def create_inec_get_id_workflow() -> Workflow:
    """Create a dedicated INEC workflow for getting candidate ID"""
    workflow = Workflow(
        name="INEC Get ID",
        description="Log in to INEC portal and retrieve candidate ID"
    )
    inec_tool = INECTool()

    # Step 1: Log in to INEC portal
    def step1(context: Dict[str, Any]) -> ToolResult:
        email = context.get("email")
        nin = context.get("nin")
        if not email or not nin:
            return ToolResult("INEC Portal", False, "", "Email and NIN required")
        return inec_tool.login(email, nin)
    workflow.add_step(step1)

    # Step 2: Get candidate ID
    def step2(context: Dict[str, Any]) -> ToolResult:
        return inec_tool.get_id()
    workflow.add_step(step2)

    return workflow


def main():
    """Main CLI interface"""
    print("[*] SupAgentic Security Orchestrator")
    print("=" * 80)

    # Register available workflows
    workflows = {
        "osint": create_osint_workflow(),
        "firmware": create_firmware_analysis_workflow(),
        "inec": create_inec_workflow(),
        "inec-get-id": create_inec_get_id_workflow(),
        "inec-security-test": create_inec_security_test_workflow()
    }

    if len(sys.argv) < 2:
        print("\nAvailable workflows:")
        for name, wf in workflows.items():
            print(f"  - {name}: {wf.description}")
        print("\nUsage: python security_orchestrator.py <workflow> [key=value]...")
        print("Examples:")
        print("  OSINT workflow: python security_orchestrator.py osint email=test@example.com username=testuser phone=+1234567890")
        print("  INEC workflow:  python security_orchestrator.py inec email=alawalmuazu@gmail.com nin=11596281680 doc_type=passport file_path=passport.jpg")
        print("  INEC Get ID:   python security_orchestrator.py inec-get-id email=alawalmuazu@gmail.com nin=11596281680")
        print("  INEC Security Test: python security_orchestrator.py inec-security-test target=https://recruitment.inecnigeria.org email=alawalmuazu@gmail.com nin=11596281680 username=alawalmuazu phone=+2348012345678")
        return

    # Get workflow name
    workflow_name = sys.argv[1]
    if workflow_name not in workflows:
        print(f"[-] Unknown workflow: {workflow_name}")
        return

    # Parse context from command line
    context = {}
    for arg in sys.argv[2:]:
        if "=" in arg:
            key, value = arg.split("=", 1)
            context[key] = value

    # Run workflow
    workflow = workflows[workflow_name]
    results = workflow.run(context)

    # Save results
    output_file = SCRIPT_DIR / f"{workflow_name}_results.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump([
            {
                "tool_name": r.tool_name,
                "success": r.success,
                "stdout": r.stdout,
                "stderr": r.stderr
            } for r in results
        ], f, indent=2)

    print(f"\n[+] Results saved to {output_file}")


if __name__ == "__main__":
    main()
