import os
import shutil
from pathlib import Path

def organize_files(folder_path):
    """
    Organize files in a folder by their type/extension.
    """
    
    # Define file categories
    file_types = {
        'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
        'Documents': ['.pdf', '.doc', '.docx', '.txt', '.xlsx', '.ppt'],
        'Videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv'],
        'Audio': ['.mp3', '.wav', '.flac', '.aac', '.m4a'],
        'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz'],
        'Code': ['.py', '.js', '.html', '.css', '.java', '.cpp']
    }
    
    # Check if folder exists
    if not os.path.exists(folder_path):
        print(f"❌ Folder '{folder_path}' not found!")
        return
    
    # Scan files in folder
    files = os.listdir(folder_path)
    organized_count = 0
    
    for file in files:
        file_path = os.path.join(folder_path, file)
        
        # Skip if it's a folder
        if os.path.isdir(file_path):
            continue
        
        # Get file extension
        file_extension = Path(file).suffix.lower()
        
        # Find matching category
        category = None
        for cat, extensions in file_types.items():
            if file_extension in extensions:
                category = cat
                break
        
        # If no category found, put in 'Other'
        if category is None:
            category = 'Other'
        
        # Create category folder if it doesn't exist
        category_folder = os.path.join(folder_path, category)
        if not os.path.exists(category_folder):
            os.makedirs(category_folder)
            print(f"📁 Created folder: {category}")
        
        # Move file to category folder
        destination = os.path.join(category_folder, file)
        shutil.move(file_path, destination)
        print(f"✓ Moved: {file} → {category}/")
        organized_count += 1
    
    print(f"\n✅ Done! Organized {organized_count} files.")

# Run it:
folder = input("Enter folder path to organize: ")
organize_files(folder)