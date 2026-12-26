# Profile setup

## Create the animated portrait

1. Add your photo as `atharva.jpeg` in the repository root, beside `ascii_portrait.py`.
2. Install Python 3.10 or newer, then install Pillow:

   ```powershell
   py -m pip install -r requirements.txt
   ```

3. Generate the animation:

   ```powershell
   py ascii_portrait.py
   ```

The script writes `assets/ascii_profile.gif`. It uses the full photo, corrects its orientation when possible, and creates a ten-frame, infinitely looping GIF. You can choose other paths with `--input` and `--output`. The source photo is not copied or uploaded by the script.

## Publish the profile

1. Put these files in a **public profile repository named `AtharvaBhargude`**. GitHub displays that repository's README on the matching profile.
2. Commit the generated `assets/ascii_profile.gif` along with the README and script.
3. In the repository's **Settings → Actions → General → Workflow permissions**, allow read and write access if the workflow cannot publish its output branch.
4. Ensure the default branch is `main`, or update the `push.branches` entry in `.github/workflows/snake.yml` to match it.
5. Run **Actions → Generate contribution snake → Run workflow** once. The workflow also refreshes the snake daily and publishes the SVGs to the `output` branch.

The profile README links to the generated assets in that repository's `output` branch. The stats, language, and streak cards are served by their respective public services and reflect the activity those services can access; they are not generated or hard-coded statistics.
