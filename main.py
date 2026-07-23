import sys
import base64
import subprocess
import os
from flask import Flask, request, jsonify

app = Flask(__name__)

def download_and_encode_video(video_id):
    """
    Download a YouTube video using yt-dlp and encode it to base64
    """
    try:
        output_file = f"{video_id}.mp4"
        url = f"https://www.youtube.com/watch?v={video_id}"
        
        result = subprocess.run(
            ["yt-dlp", "-f", "best", "-o", output_file, url],
            check=False,
            capture_output=True,
            text=True
        )
        
        if result.returncode != 0:
            return f"Error downloading video: {result.stderr}"
        
        if not os.path.exists(output_file):
            return f"Error: Output file not created"
        
        with open(output_file, "rb") as f:
            video_data = f.read()
            encoded_data = base64.b64encode(video_data).decode('utf-8')
        
        os.remove(output_file)
        
        return encoded_data
    
    except Exception as e:
        return f"Error: {str(e)}"

@app.route('/download', methods=['GET', 'POST'])
def download():
    """
    API endpoint to download and encode YouTube video
    Query parameter: video_id (the v= part of YouTube URL)
    """
    video_id = request.args.get('video_id')
    if not video_id and request.is_json:
        video_id = request.json.get('video_id')
    
    if not video_id:
        return jsonify({"error": "video_id parameter is required"}), 400
    
    result = download_and_encode_video(video_id)
    
    if result.startswith("Error"):
        return jsonify({"error": result}), 500
    
    return jsonify({"video_id": video_id, "base64_data": result})

@app.route('/', methods=['GET'])
def index():
    """
    Simple health check endpoint
    """
    return jsonify({"status": "ok", "message": "YouTube Video Downloader API is running"})

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8000)
