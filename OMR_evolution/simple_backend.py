#!/usr/bin/env python3
"""
Simple HTTP server for OMR system - handles CORS and file uploads
"""

import http.server
import socketserver
import json
import os
import urllib.parse
from datetime import datetime
import random

class OMRHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Add CORS headers
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

    def do_OPTIONS(self):
        # Handle preflight requests
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        if self.path == '/health':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {"status": "healthy", "timestamp": datetime.now().isoformat()}
            self.wfile.write(json.dumps(response).encode())
        elif self.path == '/test':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {"message": "Backend is working!", "timestamp": datetime.now().isoformat()}
            self.wfile.write(json.dumps(response).encode())
        elif self.path == '/analytics':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            # Mock analytics data
            response = {
                "total_sheets": 15,
                "average_score": 78.5,
                "max_score": 95,
                "min_score": 45,
                "subject_averages": {
                    "Python": 82.3,
                    "Data Analysis": 75.8,
                    "MySQL": 79.2,
                    "Power BI": 76.9,
                    "Adv STATS": 78.1,
                },
                "score_distribution": {
                    "0-20": 0,
                    "21-40": 1,
                    "41-60": 2,
                    "61-80": 7,
                    "81-100": 5
                }
            }
            self.wfile.write(json.dumps(response).encode())
        elif self.path.startswith('/results'):
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            # Mock results data
            results = []
            for i in range(10):
                results.append({
                    "id": i + 1,
                    "filename": f"omr_sheet_{i+1:03d}.jpg",
                    "student_id": f"STU{i+1:04d}",
                    "subject_scores": {
                        "Python": random.randint(15, 20),
                        "Data Analysis": random.randint(12, 20),
                        "MySQL": random.randint(14, 20),
                        "Power BI": random.randint(13, 20),
                        "Adv STATS": random.randint(13, 20),
                    },
                    "total_score": random.randint(70, 95),
                    "confidence_score": round(random.uniform(0.85, 0.98), 2),
                    "processing_status": "completed",
                    "created_at": datetime.now().isoformat()
                })
            
            response = {"results": results, "total": len(results)}
            self.wfile.write(json.dumps(response).encode())
        else:
            super().do_GET()

    def do_POST(self):
        if self.path == '/upload-sheets':
            try:
                # Get content length
                content_length = int(self.headers['Content-Length'])
                
                # Read the multipart data
                post_data = self.rfile.read(content_length)
                
                # Simple response for now (in a real implementation, you'd process the files)
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                
                # Mock successful upload response
                response = {
                    "message": "Files uploaded successfully!",
                    "processed": 1,
                    "errors": 0,
                    "results": [{
                        "id": random.randint(100, 999),
                        "filename": "uploaded_sheet.jpg",
                        "result": {
                            "student_id": f"STU{random.randint(1000, 9999)}",
                            "subject_scores": {
                                "Python": random.randint(15, 20),
                                "Data Analysis": random.randint(12, 20),
                                "MySQL": random.randint(14, 20),
                                "Power BI": random.randint(13, 20),
                                "Adv STATS": random.randint(16, 20)
                            },
                            "total_score": random.randint(70, 95),
                            "confidence_score": round(random.uniform(0.85, 0.98), 2),
                            "status": "completed"
                        }
                    }],
                    "error_details": []
                }
                
                self.wfile.write(json.dumps(response).encode())
                
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                response = {"error": str(e), "message": "Upload failed"}
                self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(404)
            self.end_headers()

def run_server(port=8000):
    """Run the simple HTTP server"""
    with socketserver.TCPServer(("", port), OMRHandler) as httpd:
        print(f"🚀 OMR Simple Backend Server")
        print(f"📍 Server running at: http://localhost:{port}")
        print(f"🔧 CORS enabled for all origins")
        print(f"📁 Upload endpoint: /upload-sheets")
        print(f"💡 Health check: /health")
        print(f"Press Ctrl+C to stop")
        print("=" * 50)
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 Server stopped")

if __name__ == "__main__":
    run_server()
