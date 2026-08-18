import os, pickle

# Function to sava data from file
def saveData(dObj, filename="highscore.txt"):
    try:
        # Open file in binary write mode (wb); 'with' ensures file is closed automatically
        with open(filename, "wb") as fPickle:
            # Serialize and save the data object (dObj) to file
            pickle.dump(dObj, fPickle)
    except Exception as e:
        print(f"Error saving data to {filename}: {e}")

# Function to load data from file
def loadData(filename="highscore.txt", defaultData=None):
    if defaultData is None:
        defaultData = {"gameOne": 0, "gameTwo": 0}
    # Check if the file exists in the current directory
    if os.path.exists(filename):
        try:
            # If file exists, open in binary read mode (rb)
            with open(filename, "rb") as fPickle:
                # Deserialize and return the loaded data from file
                return pickle.load(fPickle)
        except (EOFError, pickle.UnpicklingError) as e:
            print(f"Error loading data from {filename}: {e}")
    # If the file doesn't exist or fails to load, return the default data
    return defaultData
