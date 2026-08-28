$repos = @(
    "https://github.com/VILA-Lab/Dive-into-Claude-Code",
    "https://github.com/wh1te909/tacticalrmm",
    "https://github.com/0x101-Cyber-Security/NetLock-RMM",
    "https://github.com/LanternOps/breeze",
    "https://github.com/Peppermint-Lab/peppermint",
    "https://github.com/zammad/zammad",
    "https://github.com/snipe/snipe-it",
    "https://github.com/Shelf-nu/shelf.nu",
    "https://github.com/RamonSilva20/mapos",
    "https://github.com/InvoicePlane/InvoicePlane",
    "https://github.com/tikajhq/tiket",
    "https://github.com/google-ai-edge/mediapipe",
    "https://github.com/crenar8/fingerspelling-MediaPipeSVMNet",
    "https://github.com/codenigma1/LSTM_AUSLAN_Real_Time_FigerSpelling_Recognization",
    "https://github.com/Bhuribhat/ASL-Finger-Spelling-To-Text",
    "https://github.com/Plachtaa/seed-vc",
    "https://github.com/MadsLorentzen/ai-job-search",
    "https://github.com/Zackriya-Solutions/meetily",
    "https://github.com/steipete/CodexBar",
    "https://github.com/openai/codex-plugin-cc",
    "https://github.com/ogulcancelik/herdr",
    "https://github.com/alibaba/page-agent",
    "https://github.com/diegosouzapw/OmniRoute",
    "https://github.com/bradautomates/claude-video"
)

Set-Location "c:\Users\OMEN\Documents\SupAgentic\tools"

foreach ($repo in $repos) {
    $repoName = $repo.Split("/")[-1]
    if (-Not (Test-Path $repoName)) {
        Write-Host "Cloning $repoName..."
        git clone $repo
    } else {
        Write-Host "$repoName already exists."
    }
}
Write-Host "All cloning done."
