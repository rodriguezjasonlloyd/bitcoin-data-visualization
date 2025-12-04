from dash import Dash

from modules import callbacks, components


def main():
    app = Dash(__name__)

    app.index_string = """
    <!DOCTYPE html>
    <html>
        <head>
            {%metas%}
            <title>{%title%}</title>
            {%favicon%}
            {%css%}
            <style>
                body, html {
                    margin: 0;
                    padding: 0;
                }
            </style>
        </head>
        <body>
            {%app_entry%}
            <footer>
                {%config%}
                {%scripts%}
                {%renderer%}
            </footer>
        </body>
    </html>
    """

    app.layout = components.create_app_layout()
    callbacks.register_callbacks(app)
    app.run(port=8050)


if __name__ == "__main__":
    main()
