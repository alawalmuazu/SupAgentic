$repos = @(
    "https://github.com/odoo/odoo",
    "https://github.com/invoiceninja/invoiceninja",
    "https://github.com/crater-invoice/crater",
    "https://github.com/uvdesk/community-skeleton",
    "https://github.com/ultralytics/ultralytics",
    "https://github.com/opencv/opencv",
    "https://github.com/sign-language-processing/datasets",
    "https://github.com/OpenTalker/video-retalking",
    "https://github.com/run-llama/llama_index",
    "https://github.com/f/awesome-chatgpt-prompts"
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
    
    Write-Host "[$current/$total] Retrying $folderName..."
    
    # Clean up any partial failed clones
    if (Test-Path -Path $folderName) {
        # Only remove if it's an empty or broken directory, but to be safe let's just attempt git pull or skip if it actually succeeded
        # If it failed mid-clone, it might leave an empty dir or broken git. 
        # Since depth 1 is used, we can force remove and reclone to be safe.
        Write-Host "Removing partial directory $folderName..."
        Remove-Item -Recurse -Force $folderName
    }
    
    Write-Host "Cloning $folderName..."
    git clone --depth 1 $repo
}

Write-Host "Retry cloning done."
