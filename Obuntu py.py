import os
import requests
from urllib.parse import urlparse
from datetime import datetime

def ubuntu_image_fetcher():
    print(" Welcome to Ubuntu Image Fetcher — 'I am because we are.'")
    
    # Prompt user for image URL
    image_url = input("Please enter the image URL to download: ").strip()
    
    # Create FetchedImages directory if it doesn’t exist
    folder_name = "FetchedImages"
    os.makedirs(folder_name, exist_ok=True)
    
    try:
        # Attempt to fetch the image
        print(" Connecting to the community of the Internet...")
        response = requests.get(image_url, timeout=10)
        response.raise_for_status()  # Raise an error for bad status codes
        
        # Extract file name from the URL
        parsed_url = urlparse(image_url)
        file_name = os.path.basename(parsed_url.path)
        
        # If file name is empty, generate one
        if not file_name:
            file_name = f"image_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        
        # Full path to save image
        save_path = os.path.join(folder_name, file_name)
        
        # Save image in binary mode
        with open(save_path, "wb") as file:
            file.write(response.content)
        
        print(f" Image successfully fetched and saved as '{save_path}'")
        print(" In the spirit of Ubuntu — your work can now be shared with the world.")
    
    except requests.exceptions.HTTPError as http_err:
        print(f" HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print(" Connection error. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print(" Request timed out. The community may be busy — try again later.")
    except Exception as err:
        print(f" An unexpected error occurred: {err}")
    else:
        print(" Task completed successfully. You respected the web community.")
    finally:
        print(" Remember: 'I am because we are.' — Ubuntu Philosophy.")

# Run the program
if __name__ == "__main__":
    ubuntu_image_fetcher()
