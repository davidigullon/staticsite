import os
import shutil

def copy_static_to_public(source, destination):
    if os.path.exists(destination):
        shutil.rmtree(destination)
        print(f"Removing directory: {destination}")
    os.mkdir(destination)
    for item in os.listdir(source):
        full_source = os.path.join(source, item)
        print(f"Joining path: {source}/{item}")
        full_destination = os.path.join(destination, item)
        if os.path.isfile(full_source):
            shutil.copy(full_source, full_destination)
            print(f"Copy file: {full_source} -> {full_destination}")
        else:
            os.mkdir(full_destination)
            print(f"Made directory: {full_destination}")
            copy_static_to_public(full_source, full_destination)
