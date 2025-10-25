#!/usr/bin/env python3

from flask import Flask, request, jsonify
from flask_cors import CORS
import yaml
import requests
import os

app = Flask(__name__)
CORS(app)

def load_routes():
    routes_file = os.getenv('ROUTES_FILE', 'routes.yml')
    try:
        with open(routes_file, 'r') as f:
            config = yaml.safe_load(f)
            return config.get('routes', {}) if config else {}
    except FileNotFoundError:
        print(f"Warning: {routes_file} not found")
        return {}
    except yaml.YAMLError as e:
        print(f"Error parsing {routes_file}: {e}")
        return {}

def send_discord_webhook(webhook_url, content, title):
    payload = {
        "embeds": [{
            "title": title,
            "description": content,
            "color": 5814783
        }]
    }
    
    response = requests.post(webhook_url, json=payload)
    response.raise_for_status()
    return response

@app.route('/message/<channel>', methods=['POST'])
def send_message(channel):
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "Invalid JSON"}), 400
        
        content = data.get('content')
        title = data.get('title')
        
        if not content or not title:
            return jsonify({"error": "Missing 'content' or 'title' field"}), 400
        
        routes = load_routes()
        
        if channel not in routes:
            return jsonify({"error": f"Channel '{channel}' not configured"}), 404
        
        webhook_url = routes[channel].get('webhook')
        if not webhook_url:
            return jsonify({"error": f"No webhook configured for channel '{channel}'"}), 404
        
        send_discord_webhook(webhook_url, content, title)
        
        return jsonify({"status": "Message sent successfully"}), 200
        
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to send webhook: {str(e)}"}), 500
    except Exception as e:
        return jsonify({"error": f"Internal server error: {str(e)}"}), 500

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.getenv('PORT', 5000)), debug=False)