from flask import Flask, request
import git

PROJECTPATH = './myproject'

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def webhook():
    if request.method == 'POST':
        repo = git.Repo(PROJECTPATH)
        origin = repo.remotes.origin
        # Fix the line break in the following line
        repo.create_head('master', origin.refs.master).set_tracking_branch(origin.refs.master).checkout()
        origin.pull()
        return '', 200
    else:
        return '', 400

# Below here follows your python back-end code