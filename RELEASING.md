# How a release works

1. A tested package arrives with the finished app files.
2. They go on a branch named `release-<version>`, with a pull request to `main`.
3. The **Release check** runs: no private files, one matching and higher version, and the app starts in Chrome.
4. The owner reviews and merges. Nobody else merges. That is the approval.
5. GitHub Pages publishes to the same address. **Keep version** saves a tag and a downloadable copy.
6. The app finds the new version when it opens, downloads it completely, and installs it at the next start. Libraries and progress stay on each device.

## Roll back
Actions, **Prepare rollback**, Run workflow, enter a version such as `5.8.0`. Open the pull request from the link in the run summary and merge it. Installed apps follow at their next starts.

## Never in this repository
Structures, worlds, packs, Minecraft textures, library backups and the private farm file.
Never rename the repository: every installed app and library belongs to its address.
