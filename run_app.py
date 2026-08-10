import webview
from app import app, socketio


def start_completely_new_port_app():
    # बैकग्राउंड में Flask सर्वर को आपके असली IP पर शुरू करना
    socketio.start_background_task(
        target=lambda: socketio.run(app, host="0.0.0.0", port=8080, debug=False, use_reloader=False,
                                    allow_unsafe_werkzeug=True)
    )

    # स्क्रीन को सीधे आपके कंप्यूटर के असली वाई-फाई IP पर हिट कराना
    window = webview.create_window(
        title='Skill Swap App Mobile',
        url="http://192.168.1",
        width=360,
        height=640,
        resizable=False
    )

    webview.start()


if __name__ == '__main__':
    start_completely_new_port_app()
    webview.start()


if __name__ == '__main__':
    start_completely_new_port_app()
