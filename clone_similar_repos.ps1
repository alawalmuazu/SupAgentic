$repos = @(
    "https://github.com/Aider-AI/aider",
    "https://github.com/cline/cline",
    "https://github.com/langchain-ai/langchain",
    "https://github.com/Significant-Gravitas/AutoGPT",
    "https://github.com/mem0ai/mem0",
    "https://github.com/cpacker/MemGPT",
    "https://github.com/e2b-dev/awesome-ai-agents",
    "https://github.com/kyrolabs/awesome-langchain",
    "https://github.com/Nutlope/v0-chat",
    "https://github.com/abi/screenshot-to-code",
    "https://github.com/openai/swarm",
    "https://github.com/microsoft/autogen",
    "https://github.com/browser-use/browser-use",
    "https://github.com/skyvern-ai/skyvern",
    "https://github.com/Ylianst/MeshCentral",
    "https://github.com/rustdesk/rustdesk",
    "https://github.com/ansible/ansible",
    "https://github.com/saltstack/salt",
    "https://github.com/chatwoot/chatwoot",
    "https://github.com/freescout-helpdesk/freescout",
    "https://github.com/glpi-project/glpi",
    "https://github.com/inventree/InvenTree",
    "https://github.com/hay-kot/homebox",
    "https://github.com/frappe/erpnext",
    "https://github.com/odoo/odoo",
    "https://github.com/invoiceninja/invoiceninja",
    "https://github.com/crater-invoice/crater",
    "https://github.com/uvdesk/community-skeleton",
    "https://github.com/ultralytics/ultralytics",
    "https://github.com/opencv/opencv",
    "https://github.com/sign-language-processing/datasets",
    "https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI",
    "https://github.com/OpenTalker/video-retalking",
    "https://github.com/Fudan-FVL/VideoCrafter",
    "https://github.com/feder-cr/linkedIn_auto_jobs_applier_with_AI",
    "https://github.com/calcom/cal.com",
    "https://github.com/raycast/raycast-extensions",
    "https://github.com/run-llama/llama_index",
    "https://github.com/langchain-ai/langgraph",
    "https://github.com/Kong/kong",
    "https://github.com/TykTechnologies/tyk",
    "https://github.com/f/awesome-chatgpt-prompts",
    "https://github.com/danielmiessler/fabric",
    "https://github.com/tree-sitter/tree-sitter"
)

Set-Location -Path "c:\Users\OMEN\Documents\SupAgentic\tools"

$total = $repos.Count
$current = 0

foreach ($repo in $repos) {
    $current++
    $folderName = ($repo -split "/")[-1]
    if ($folderName -match "\.git$") {
        $folderName = $folderName -replace "\.git$", ""
    }
    
    Write-Host "[$current/$total] Processing $folderName..."
    
    if (!(Test-Path -Path $folderName)) {
        Write-Host "Cloning $folderName..."
        git clone --depth 1 $repo
    } else {
        Write-Host "$folderName already exists, skipping."
    }
}

Write-Host "All cloning done."
