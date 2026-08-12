from app import create_app
from app.config import Config

app = create_app()

def main():
    app.run(
        host=Config.FLASK_HOST, port=int(Config.FLASK_PORT), debug=Config.FLASK_DEBUG
    )

if __name__ == "__main__":
    main()
