# Data transformation module for vehicle data
# Converts raw HTML data to structured JSON format

import os
import pandas as pd
from scrapp_indiv_1 import scrapping_index_html
from json_repair import repair_json
def extract_file_info(file_path):
  """Parse file path and extract vehicle info
  
  Args:
    file_path: Full file path with format: brand-model/year/config/index.html
  
  Returns:
    List: [brand, model, year, config]
  """
  file_path = file_path.replace("\\", "/")
  segments = file_path.split("/")
  
  if len(segments) < 2 or segments[-1] != "index.html":
    return ""
  
  segments = segments[:-1]
  
  marque = ""
  modele = ""
  annee = ""
  config = ""
  
  if len(segments) >= 1:
    marque_full = segments[0].split("-")
    marque = marque_full[0]
    modele = ' '.join(marque_full[1:])
  
  if len(segments) >= 2:
    annee = segments[1]
  if len(segments) >= 3:
    config = segments[2].replace("+", " ")
  
  return [marque, modele, annee, config]


def find_index_html_files(folder_path):
  """Recursively find and scrape all index.html files
  
  Args:
    folder_path: Root directory to search
  
  Returns:
    List: [file_path, characteristics] pairs
  """
  index_html_files = []
  i = 0
  
  for root, dirs, files in os.walk(folder_path):
    if len(dirs) == 0 and len(files) == 1 and files[0] == "index.html":
      if i < 10:
        file_path = os.path.join(root, files[0])
        caracteristiques = scrapping_index_html(filepath=file_path)
        i += 1
        print(i)
        file_path = file_path.replace("C:\\My Web Sites\\v7\\www.caradisiac.com\\fiches-techniques\\modele--", "")
        index_html_files.append([file_path, caracteristiques])
  
  return index_html_files


def extract_column_names(row):
  """Extract column names from characteristics data"""
  return [case[0] for case in row]


def distribute_characteristics(row):
  """Extract values from characteristics data"""
  return [data for col, data in row]


def clear_output_folder(folder):
  """Remove all files from output directory"""
  for file in os.listdir(folder):
    file_path = os.path.join(folder, file)
    if os.path.isfile(file_path):
      os.remove(file_path)


def main():
  """Main ETL pipeline orchestration"""
  clear_output_folder('../Output')
  
  # Find all vehicle specifications
  folder_path = "C:\\My Web Sites\\v7\\www.caradisiac.com\\fiches-techniques\\"
  results = find_index_html_files(folder_path)
  
  # Create DataFrame from results
  df = pd.DataFrame(results, columns=["Chemin", "Caracteristiques"])
  print(df["Caracteristiques"][0])
  
  # Extract column names from characteristics
  column_names = extract_column_names(df["Caracteristiques"][0])
  
  # Parse file paths into structured columns
  df[["Marque", "Modele", "Annee", "Config"]] = df["Chemin"].apply(extract_file_info).apply(pd.Series)
  df[column_names] = df["Caracteristiques"].apply(distribute_characteristics).apply(pd.Series)
  
  # Clean data: remove rows with missing values
  df.dropna(inplace=True)
  
  # Remove path and characteristics columns
  df = df.drop([df.columns[0], df.columns[1]], axis=1)
  
  # Export to Excel
  print("LOADING IN EXCEL FILE ...")
  df.to_excel("../Output/output.xlsx", sheet_name='vehicles')
  
  print("LOADING IN JSON ...")
  repair_json(df)
  
  print("✅ ETL pipeline complete")


if __name__=="__main__":
    main()