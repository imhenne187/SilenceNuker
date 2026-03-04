# Silence Nuker

Silence Nuker is a specialized tool designed for server management and testing in Discord.

## Setup Instructions

1. **Install Dependencies**
   Ensure you have Python installed, then install the required libraries:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configuration**
   The script uses a configuration file named `session.json`. You can use the provided `session.json.example` as a template.
   
   - Rename `session.json.example` to `session.json`.
   - Add your bot tokens to the `Token` list.
   - Configure the `whitelist` with user IDs that should be ignored during operations.
   - Set custom names for roles, channels, and guild settings.

3. **Running the Script**
   Start the application by running:
   ```bash
   python3 main.py session.json #session.json is optional (config)
   ```

## Usage

Once the script is running:
- You will be prompted to enter a token if none are found in the configuration.
- Select the server you wish to target by entering its ID or corresponding number.
- Use the menu to select specific actions.

## Disclaimer

This tool is provided for educational and authorized testing purposes only. Using this tool on servers without explicit permission is a violation of Discord's Terms of Service and may lead to account termination. The developers are not responsible for any misuse. This tool might also have Bugs and is not 100% stable because i didnt test everything.
