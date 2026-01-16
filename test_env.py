from dotenv import load_dotenv
import os

# Load from current directory
load_dotenv()

api_key = os.getenv('OPENAI_API_KEY')
if api_key:
    print(f"✓ API Key found: {api_key[:20]}...{api_key[-10:]}")
    print(f"  Length: {len(api_key)} characters")
else:
    print("✗ API Key NOT found in environment")
    print("  Make sure .env file exists and contains OPENAI_API_KEY")
