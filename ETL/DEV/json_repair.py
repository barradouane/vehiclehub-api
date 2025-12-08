# JSON validation and repair module
# Ensures JSON data is properly formatted and parseable

import json


def repair_json(df):
  """Convert DataFrame to JSON and ensure valid formatting
  
  Args:
    df: Pandas DataFrame to export
  
  Returns:
    None (writes to ../Output/data.json)
  """
  # Convert DataFrame to JSON
  json_data = df.to_json(orient='records')
  json_file_path = '../Output/data.json'
  
  # Write raw JSON
  with open(json_file_path, 'w', encoding='utf-8') as file:
    file.write(json_data)
  
  print("✅ JSON data written to file")
  
  # Read and validate JSON
  with open(json_file_path, 'r', encoding='utf-8') as file:
    try:
      json_data = json.load(file)
      # Format with proper indentation
      repaired_json = json.dumps(json_data, indent=4, ensure_ascii=False)
      
      # Write formatted JSON
      with open(json_file_path, 'w', encoding='utf-8') as file:
        file.write(repaired_json)
      
      print("✅ JSON validation passed")
    
    except json.JSONDecodeError as e:
      print(f"❌ JSON decode error: {str(e)}")
  
  return None
