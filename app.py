from flask import Flask
app = Flask (__name__)

@qpp.route('/')
def hoem():
    return "Hello, Devops world"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

