from dotenv import load_dotenv
import cowsay
import os

load_dotenv()

cowsay.cow(f"your secret is... {os.getenv("SECRET_KEY")}")
