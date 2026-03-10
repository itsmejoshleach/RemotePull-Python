# GitHub Webhook Auto-Pull Server

This project is a small Flask webhook server that automatically pulls the latest code from a GitHub repository when a push occurs.

It is designed to run on a remote machine (server, Raspberry Pi, or workstation) so that whenever new code is pushed to GitHub, the remote machine updates its local copy automatically.

This is useful for:
- Lightweight deployments
- Personal servers
- Development environments
- Automatically updating remote tools or services


## How It Works

1. The Flask app exposes a `/webhook` endpoint.
2. GitHub sends a POST request to this endpoint when a push occurs.
3. The server connects to the local repository and pulls the latest changes from the `origin` remote.
4. The local codebase updates automatically.


## Project Structure

.
|-- main.py  
|-- requirements.txt  
|-- README.md  


## Installation

Clone the repository onto the remote machine:

git clone https://github.com/itsmejoshleach/RemotePull-Python.git  
cd RemotePull-Python

Install dependencies:

pip install -r requirements.txt


## Configuration

Inside `main.py`, set the path to your local repository:

PROJECTPATH = './myproject'

This should point to the directory of the Git repository that will be updated when the webhook is triggered.


## Running the Server

Start the Flask server:

python main.py

The webhook endpoint will then be available at:

http://your-server-ip/webhook


## GitHub Webhook Setup

1. Go to your repository on GitHub.
2. Open:

Settings → Webhooks → Add webhook

3. Configure the webhook:

Payload URL  
http://your-server-ip/webhook

Content Type  
application/json

Events  
Just the push event

Then save the webhook.


## Example Workflow

1. You push code to GitHub:

git push origin master

2. GitHub sends a webhook request.

3. Your server receives the request and performs:

git pull

4. The remote repository updates automatically.


## Requirements

Listed in `requirements.txt`:

git  
flask

You will also need Git installed on the system.


## Security Note

This example webhook does not validate GitHub signatures.

For production use, consider adding:
- Webhook secret validation
- IP allow-listing
- HTTPS


## License

GNU GENERAL PUBLIC LICENSE