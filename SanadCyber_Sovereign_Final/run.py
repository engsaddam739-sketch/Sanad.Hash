from app import create_app

app = create_app()

if __name__ == '__main__':
    # Use reloader=False and port 8080 to avoid Windows-specific port 5000 conflicts
    app.run(host='0.0.0.0', port=8080, debug=True, use_reloader=False)
