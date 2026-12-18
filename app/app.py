# app/app.py

from flask import Flask, render_template, Response, request, jsonify, redirect
import cv2
from app.emotion_detector import detect_emotion_from_frame
from app.music_generator import generate_music_from_emotion

camera = cv2.VideoCapture(0)

def create_app():
    app = Flask(__name__)

    @app.route('/')
    def index():
        return render_template('index.html')

    def gen_frames():
        while True:
            if not camera.isOpened():
                break
            success, frame = camera.read()
            if not success:
                break
            _, buffer = cv2.imencode('.jpg', frame)
            frame_bytes = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

    @app.route('/video_feed')
    def video_feed():
        return Response(gen_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

    @app.route('/detect_emotion', methods=['POST'])
    def detect_emotion():
        emotion = "Neutral"
        camera_active = camera.isOpened()
        if camera_active:
            success, frame = camera.read()
            if success:
                emotion = detect_emotion_from_frame(frame)
        
        # Look up YouTube song for the detected emotion
        song_data = generate_music_from_emotion(emotion)
        return jsonify({
            'emotion': emotion,
            'camera_active': camera_active,
            'song': song_data
        })

    @app.route('/generate_music', methods=['POST'])
    def generate_music():
        data = request.get_json() or {}
        emotion = data.get('emotion', 'Neutral')
        song_data = generate_music_from_emotion(emotion)
        return jsonify({
            'status': f'Music found for {emotion}',
            'emotion': emotion,
            'song': song_data
        })

    @app.route('/redirect_music')
    def redirect_music():
        emotion = request.args.get('emotion', 'Neutral')
        song_data = generate_music_from_emotion(emotion)
        return redirect(song_data['watch_url'])

    return app
