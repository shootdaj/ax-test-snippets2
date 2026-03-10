"""Vercel serverless entry point for Flask app."""
from app import app

# Vercel expects a WSGI app variable
app = app
