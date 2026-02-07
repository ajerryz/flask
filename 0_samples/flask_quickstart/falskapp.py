from flask import Flask

app = Flask(__name__)


@app.route('/health_check')
def health_check():
    return {
        'status': 'UP',
    }


if __name__ == '__main__':
    # 启动flask
    app.run(debug=True, port=8080)
