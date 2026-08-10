import webview
from app import app, socketio


def start_network_app():
    # यह कोड आपके कंप्यूटर के फ्लास्क सर्वर को पूरे नेटवर्क पर ओपन कर देगा
    socketio.start_background_task(
        target=lambda: socketio.run(app, host="0.0.0.0", port=8080, debug=False, use_reloader=False,
                                    allow_unsafe_werkzeug=True)
    )

    # यहाँ हमने बिल्कुल सटीक और असली वाई-फाई आईपी डाला है ताकि कोई एरर न आए
    window = webview.create_window(
        title='Skill Swap Network App',
        url="http://localhost:8080/"
,
        width=360,
        height=640,
        resizable=False
    )

    webview.start()


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
