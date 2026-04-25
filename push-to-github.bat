@echo off
echo Completing merge and pushing to GitHub...

REM Set git editor to notepad for easier editing
git config core.editor notepad

REM Abort any stuck merge
git merge --abort 2>nul

REM Pull with merge strategy
git pull Fintech-Project-Hackathon main --no-edit --strategy-option theirs

REM Push changes
git push Fintech-Project-Hackathon main

echo.
echo Done! Check above for any errors.
pause
