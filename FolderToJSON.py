import os
import json
from datetime import datetime

def get_readable_time(timestamp):
    dt_object = datetime.fromtimestamp(timestamp)
    return dt_object.strftime('%Y-%m-%d %H:%M:%S')

def scan_directory_recursive(current_path):
    folder_name = os.path.basename(current_path)
    if not folder_name:
        folder_name = current_path

    current_folder_data = {
        "name": folder_name,
        "type": "directory",
        "path": current_path,
        "children": []
    }

    try:
        items_inside = os.listdir(current_path)
    except PermissionError:
        print(f"Permission denied: {current_path}")
        current_folder_data["error"] = "Permission Denied"
        return current_folder_data

    for item_name in items_inside:
        full_item_path = os.path.join(current_path, item_name)

        if os.path.isfile(full_item_path):
            size_bytes = os.path.getsize(full_item_path)
            mtime_raw = os.path.getmtime(full_item_path)
            ctime_raw = os.path.getctime(full_item_path)

            file_data = {
                "name": item_name,
                "type": "file",
                "size_bytes": size_bytes,
                "modified_date": get_readable_time(mtime_raw),
                "created_date": get_readable_time(ctime_raw)
            }
            current_folder_data["children"].append(file_data)

        elif os.path.isdir(full_item_path):
            subfolder_data = scan_directory_recursive(full_item_path)
            current_folder_data["children"].append(subfolder_data)

    return current_folder_data

def save_data_to_json(data, filename):
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        print(f"Successfully saved to {filename}")
    except Exception as e:
        print(f"Error saving JSON: {e}")

if __name__ == "__main__":
    folder_path = r"C:\Users\pp_ad\Desktop\UNI"
    output_file = "folder_structure.json"

    if os.path.exists(folder_path):
        folder_data = scan_directory_recursive(folder_path)
        save_data_to_json(folder_data, output_file)
    else:
        print("Folder not found.")